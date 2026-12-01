# Savdo Daftar — So'rovnoma: бот, в котором агенты LAZA заполняют анкету продавцов.
# Запуск: python bot.py   (настройки — в файле .env)
import asyncio
import html
import logging
import os
import re
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path

from aiogram import BaseMiddleware, Bot, Dispatcher, F, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import BaseFilter, Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    CallbackQuery, ErrorEvent, FSInputFile, InlineKeyboardButton, InlineKeyboardMarkup,
    KeyboardButton, Message, ReplyKeyboardMarkup,
)
from dotenv import load_dotenv

import db
import questions as Q
import report

# ---------- Настройки и журнал ----------
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
ADMIN_IDS = {int(x) for x in re.findall(r"\d+", os.getenv("ADMIN_IDS", ""))}

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        RotatingFileHandler(LOG_DIR / "bot.log", maxBytes=5_000_000, backupCount=3, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("sorov")
router = Router()

# Кнопки нижнего меню
BTN_NEW = "📝 Yangi so'rovnoma"
BTN_CANCEL = "❌ Bekor qilish"
BTN_RESULTS = "📊 Итоги"
BTN_AGENTS = "👥 Агенты"


def who(u) -> str:
    return f"{u.id} ({u.full_name})"


def is_admin(uid: int) -> bool:
    return uid in ADMIN_IDS


def can_use(uid: int) -> bool:
    return is_admin(uid) or db.is_agent(uid)


def main_menu(uid: int) -> ReplyKeyboardMarkup:
    rows = [[KeyboardButton(text=BTN_NEW)]]
    if is_admin(uid):
        rows.append([KeyboardButton(text=BTN_RESULTS), KeyboardButton(text=BTN_AGENTS)])
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)


CANCEL_MENU = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=BTN_CANCEL)]], resize_keyboard=True)


def kb(q: str, options: dict) -> InlineKeyboardMarkup:
    """Кнопки ответа на вопрос — по одной в строке."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t, callback_data=f"a:{q}:{code}")] for code, t in options.items()
    ])


def kb_q2(chosen: list[str]) -> InlineKeyboardMarkup:
    """Кнопки 2-го вопроса: можно отметить несколько, внизу «Tayyor»."""
    rows = [
        [InlineKeyboardButton(text=("✅ " if code in chosen else "▫️ ") + t, callback_data=f"t:q2:{code}")]
        for code, t in Q.Q2_OPTIONS.items()
    ]
    rows.append([InlineKeyboardButton(text="Tayyor ✅", callback_data="d:q2")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# ---------- Фильтры и защита ----------
class Allowed(BaseFilter):
    """Пропускает только агентов и владельца."""
    async def __call__(self, event: Message | CallbackQuery) -> bool:
        ok = can_use(event.from_user.id)
        if not ok:
            log.warning("Нет доступа: %s", who(event.from_user))
        return ok


class AdminOnly(BaseFilter):
    async def __call__(self, event: Message | CallbackQuery) -> bool:
        return is_admin(event.from_user.id)


class AntiDoubleClick(BaseMiddleware):
    """Игнорирует одинаковые нажатия одного человека в течение 1,5 секунды."""
    def __init__(self, ttl: float = 1.5):
        self.ttl, self.recent = ttl, {}

    async def __call__(self, handler, event: CallbackQuery, data):
        key, now = (event.from_user.id, event.data), time.monotonic()
        if now - self.recent.get(key, 0) < self.ttl:
            await event.answer()
            return
        self.recent[key] = now
        return await handler(event, data)


class Form(StatesGroup):
    shop = State()
    seller = State()
    phone = State()
    q1 = State()
    q1_program = State()
    q2 = State()
    q2_other = State()
    q3 = State()
    q4 = State()
    q5 = State()
    q6 = State()
    q7 = State()
    confirm = State()


# ---------- Старт и доступ ----------
@router.message(CommandStart())
async def start(m: Message, state: FSMContext, bot: Bot):
    await state.clear()
    uid = m.from_user.id
    if can_use(uid):
        await m.answer(
            "Assalomu alaykum! Bu — <b>Savdo Daftar</b> so'rovnoma boti.\n"
            f"Yangi so'rovnoma uchun «{BTN_NEW}» tugmasini bosing.",
            reply_markup=main_menu(uid),
        )
        return
    # Чужой человек: отправляем владельцу запрос на доступ
    await m.answer(
        "Bu bot faqat agentlar uchun. Ruxsat so'rovi rahbarga yuborildi, kuting.\n"
        "<i>Бот только для агентов. Запрос на доступ отправлен руководителю.</i>"
    )
    log.info("Запрос доступа: %s", who(m.from_user))
    btns = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="✅ Разрешить", callback_data=f"ok:{uid}"),
        InlineKeyboardButton(text="❌ Отклонить", callback_data=f"no:{uid}"),
    ]])
    name = html.escape(m.from_user.full_name)
    uname = f" @{m.from_user.username}" if m.from_user.username else ""
    for admin in ADMIN_IDS:
        try:
            await bot.send_message(admin, f"🔑 Просит доступ к анкете: <b>{name}</b>{uname} (ID {uid})",
                                   reply_markup=btns)
        except Exception:
            log.exception("Не удалось написать владельцу %s", admin)


@router.callback_query(AdminOnly(), F.data.regexp(r"^(ok|no):\d+$"))
async def access_decision(c: CallbackQuery, bot: Bot):
    action, uid = c.data.split(":")
    uid = int(uid)
    await c.message.edit_reply_markup(reply_markup=None)
    if action == "ok":
        chat = await bot.get_chat(uid)
        name = chat.full_name or str(uid)
        db.add_agent(uid, name)
        log.info("Владелец %s дал доступ агенту %s (%s)", who(c.from_user), uid, name)
        await c.message.answer(f"✅ Доступ выдан: {html.escape(name)}")
        await bot.send_message(uid, "✅ Ruxsat berildi! /start ni bosing.")
    else:
        log.info("Владелец %s отклонил доступ %s", who(c.from_user), uid)
        await c.message.answer("Доступ отклонён.")
    await c.answer()


# ---------- Отмена в любой момент ----------
@router.message(Allowed(), F.text.in_({BTN_CANCEL, "/cancel"}))
async def cancel(m: Message, state: FSMContext):
    await state.clear()
    log.info("Отмена анкеты: %s", who(m.from_user))
    await m.answer("So'rovnoma bekor qilindi.", reply_markup=main_menu(m.from_user.id))


# ---------- Анкета ----------
@router.message(Allowed(), F.text == BTN_NEW)
async def new_form(m: Message, state: FSMContext):
    await state.clear()
    await state.set_state(Form.shop)
    await m.answer(Q.INTRO, reply_markup=CANCEL_MENU)


def clean_text(m: Message, max_len: int = 100) -> str | None:
    t = (m.text or "").strip()
    if not t or t.startswith("/"):
        return None
    return t[:max_len]


@router.message(Allowed(), Form.shop)
async def got_shop(m: Message, state: FSMContext):
    t = clean_text(m)
    if not t:
        await m.answer("Do'kon nomini matn bilan yozing:")
        return
    await state.update_data(shop=t)
    await state.set_state(Form.seller)
    await m.answer(Q.ASK_NAME)


@router.message(Allowed(), Form.seller)
async def got_seller(m: Message, state: FSMContext):
    t = clean_text(m)
    if not t:
        await m.answer(Q.ASK_NAME)
        return
    await state.update_data(seller=t)
    await state.set_state(Form.phone)
    skip = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="O'tkazib yuborish", callback_data="skip_phone")]])
    await m.answer(Q.ASK_PHONE, reply_markup=skip)


def norm_phone(text: str) -> str | None:
    """Приводит номер к виду +998 90 123 45 67. Принимает 9 цифр или 12 с 998."""
    d = re.sub(r"\D", "", text or "")
    if len(d) == 9:
        d = "998" + d
    if len(d) != 12 or not d.startswith("998"):
        return None
    return f"+{d[:3]} {d[3:5]} {d[5:8]} {d[8:10]} {d[10:]}"


async def ask_q1(msg: Message, state: FSMContext):
    await state.set_state(Form.q1)
    await msg.answer(Q.Q1, reply_markup=kb("q1", Q.Q1_OPTIONS))


@router.message(Allowed(), Form.phone)
async def got_phone(m: Message, state: FSMContext):
    p = norm_phone(m.text or "")
    if not p:
        await m.answer(Q.BAD_PHONE)
        return
    await state.update_data(phone=p)
    await ask_q1(m, state)


@router.callback_query(Allowed(), Form.phone, F.data == "skip_phone")
async def skip_phone(c: CallbackQuery, state: FSMContext):
    await c.message.edit_reply_markup(reply_markup=None)
    await state.update_data(phone="")
    await ask_q1(c.message, state)
    await c.answer()


async def mark_answer(c: CallbackQuery, question: str, answer: str):
    """Заменяет кнопки на выбранный ответ — второй раз нажать нельзя."""
    await c.message.edit_text(f"{question}\n\n➡️ <b>{html.escape(answer)}</b>", reply_markup=None)


# Порядок вопросов после q2: (состояние, ключ, текст, варианты, следующий)
SIMPLE = {
    "q1": (Form.q1, Q.Q1, Q.Q1_OPTIONS),
    "q3": (Form.q3, Q.Q3, Q.Q3_OPTIONS),
    "q4": (Form.q4, Q.Q4, Q.Q4_OPTIONS),
    "q5": (Form.q5, Q.Q5, Q.Q5_OPTIONS),
    "q6": (Form.q6, Q.Q6, Q.Q6_OPTIONS),
    "q7": (Form.q7, Q.Q7, Q.Q7_OPTIONS),
}
NEXT = {"q3": "q4", "q4": "q5", "q5": "q6", "q6": "q7", "q7": None}


async def ask(msg: Message, state: FSMContext, q: str):
    st, text, opts = SIMPLE[q]
    await state.set_state(st)
    await msg.answer(text, reply_markup=kb(q, opts))


@router.callback_query(Allowed(), F.data.startswith("a:"))
async def simple_answer(c: CallbackQuery, state: FSMContext):
    _, q, code = c.data.split(":")
    st, text, opts = SIMPLE.get(q, (None, None, {}))
    if st is None or await state.get_state() != st.state or code not in opts:
        await c.answer("Bu tugma eskirgan.", show_alert=False)
        return
    await state.update_data(**{q: code})
    await mark_answer(c, text, opts[code])
    await c.answer()
    if q == "q1":
        if code == "dastur":
            await state.set_state(Form.q1_program)
            await c.message.answer(Q.ASK_PROGRAM)
        else:
            await start_q2(c.message, state)
        return
    nxt = NEXT[q]
    if nxt:
        await ask(c.message, state, nxt)
    else:
        await show_confirm(c.message, state)


@router.message(Allowed(), Form.q1_program)
async def got_program(m: Message, state: FSMContext):
    t = clean_text(m)
    if not t:
        await m.answer(Q.ASK_PROGRAM)
        return
    await state.update_data(q1_program=t)
    await start_q2(m, state)


async def start_q2(msg: Message, state: FSMContext):
    await state.set_state(Form.q2)
    await state.update_data(q2=[])
    await msg.answer(Q.Q2, reply_markup=kb_q2([]))


@router.callback_query(Allowed(), Form.q2, F.data.startswith("t:q2:"))
async def toggle_q2(c: CallbackQuery, state: FSMContext):
    code = c.data.split(":")[2]
    if code not in Q.Q2_OPTIONS:
        await c.answer()
        return
    chosen = list((await state.get_data()).get("q2", []))
    chosen.remove(code) if code in chosen else chosen.append(code)
    await state.update_data(q2=chosen)
    await c.message.edit_reply_markup(reply_markup=kb_q2(chosen))
    await c.answer()


@router.callback_query(Allowed(), Form.q2, F.data == "d:q2")
async def done_q2(c: CallbackQuery, state: FSMContext):
    chosen = (await state.get_data()).get("q2", [])
    if not chosen:
        await c.answer(Q.Q2_EMPTY, show_alert=True)
        return
    await mark_answer(c, Q.Q2, "; ".join(Q.Q2_OPTIONS[x] for x in chosen))
    await c.answer()
    if "boshqa" in chosen:
        await state.set_state(Form.q2_other)
        await c.message.answer(Q.ASK_OTHER)
    else:
        await ask(c.message, state, "q3")


@router.message(Allowed(), Form.q2_other)
async def got_other(m: Message, state: FSMContext):
    t = clean_text(m, 200)
    if not t:
        await m.answer(Q.ASK_OTHER)
        return
    await state.update_data(q2_other=t)
    await ask(m, state, "q3")


def card(d: dict) -> str:
    """Карточка анкеты на узбекском — для проверки агентом."""
    e = html.escape
    q1 = Q.Q1_OPTIONS[d["q1"]] + (f" ({e(d['q1_program'])})" if d.get("q1_program") else "")
    q2 = "; ".join(Q.Q2_OPTIONS[x] for x in d["q2"]) + (f" ({e(d['q2_other'])})" if d.get("q2_other") else "")
    return (
        f"🏪 <b>{e(d['shop'])}</b>\n👤 {e(d['seller'])}\n📞 {d.get('phone') or '—'}\n\n"
        f"1. {q1}\n2. {e(q2)}\n3. {Q.Q3_OPTIONS[d['q3']]}\n4. {Q.Q4_OPTIONS[d['q4']]}\n"
        f"5. {Q.Q5_OPTIONS[d['q5']]}\n6. {Q.Q6_OPTIONS[d['q6']]}\n7. {Q.Q7_OPTIONS[d['q7']]}"
    )


async def show_confirm(msg: Message, state: FSMContext):
    await state.set_state(Form.confirm)
    d = await state.get_data()
    btns = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="✅ Saqlash", callback_data="save"),
        InlineKeyboardButton(text="❌ Bekor qilish", callback_data="drop"),
    ]])
    await msg.answer("Tekshiring:\n\n" + card(d), reply_markup=btns)


@router.callback_query(Allowed(), Form.confirm, F.data.in_({"save", "drop"}))
async def confirm(c: CallbackQuery, state: FSMContext, bot: Bot):
    await c.message.edit_reply_markup(reply_markup=None)  # сразу убираем кнопки
    uid = c.from_user.id
    if c.data == "drop":
        await state.clear()
        await c.message.answer("So'rovnoma bekor qilindi.", reply_markup=main_menu(uid))
        await c.answer()
        return
    d = await state.get_data()
    d.update(agent_id=uid, agent_name=c.from_user.full_name)
    num = db.save_answer(d)
    await state.clear()
    log.info("Анкета №%s сохранена агентом %s: %s", num, who(c.from_user),
             {k: d.get(k) for k in ("shop", "q1", "q2", "q3", "q4", "q5", "q6", "q7")})
    await c.message.answer(f"✅ Saqlandi (№{num}).\n\n{Q.THANKS_HINT}", reply_markup=main_menu(uid))
    await c.answer()
    # Короткое уведомление владельцу
    e = html.escape
    note = (
        f"📝 Анкета №{num} — {e(d['shop'])} (агент {e(d['agent_name'])})\n"
        f"Нужен бот: <b>{Q.RU['q5'][d['q5']]}</b> · Платить: {Q.RU['q6'][d['q6']]} · "
        f"Пробует: {Q.RU['q7'][d['q7']]}"
    )
    for admin in ADMIN_IDS:
        if admin != uid:
            try:
                await bot.send_message(admin, note)
            except Exception:
                log.exception("Не удалось уведомить владельца %s", admin)


@router.callback_query(Allowed(), F.data.in_({"save", "drop", "skip_phone", "d:q2"}) | F.data.startswith("t:q2:"))
async def stale(c: CallbackQuery):
    await c.answer("Bu tugma eskirgan.")


# ---------- Владелец: итоги и агенты ----------
@router.message(AdminOnly(), F.text == BTN_RESULTS)
async def results(m: Message):
    rows = db.all_answers()
    log.info("Итоги запросил %s: %s анкет", who(m.from_user), len(rows))
    await m.answer(report.summary_text(rows))
    if rows:
        path = Path(tempfile.gettempdir()) / f"savdo_daftar_anketa_{db.now_str()[:10].replace('.', '-')}.xlsx"
        report.build_excel(rows, path)
        await m.answer_document(FSInputFile(path), caption="Все анкеты в Excel")


@router.message(AdminOnly(), F.text == BTN_AGENTS)
async def agents(m: Message):
    lst = db.list_agents()
    if not lst:
        await m.answer("Агентов пока нет. Агент должен открыть бота и нажать «Start» — вам придёт запрос.")
        return
    rows = [[InlineKeyboardButton(text=f"🗑 {a['name']}", callback_data=f"rm:{a['tg_id']}")] for a in lst]
    text = "👥 Агенты с доступом:\n" + "\n".join(f"• {html.escape(a['name'])} (с {a['added_at'][:10]})" for a in lst)
    text += "\n\nЧтобы закрыть доступ, нажмите на имя."
    await m.answer(text, reply_markup=InlineKeyboardMarkup(inline_keyboard=rows))


@router.callback_query(AdminOnly(), F.data.regexp(r"^rm:\d+$"))
async def remove_ask(c: CallbackQuery):
    uid = int(c.data.split(":")[1])
    btns = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="✅ Да, закрыть доступ", callback_data=f"rmok:{uid}"),
        InlineKeyboardButton(text="❌ Отмена", callback_data="rmno"),
    ]])
    await c.message.answer(f"Закрыть доступ агенту ID {uid}? Его анкеты сохранятся.", reply_markup=btns)
    await c.answer()


@router.callback_query(AdminOnly(), F.data.regexp(r"^rmok:\d+$") | (F.data == "rmno"))
async def remove_do(c: CallbackQuery):
    await c.message.edit_reply_markup(reply_markup=None)
    if c.data == "rmno":
        await c.message.answer("Отменено.")
    else:
        uid = int(c.data.split(":")[1])
        db.remove_agent(uid)
        log.info("Владелец %s закрыл доступ агенту %s", who(c.from_user), uid)
        await c.message.answer("Доступ закрыт.")
    await c.answer()


# ---------- Всё остальное ----------
@router.message(Allowed())
async def fallback(m: Message, state: FSMContext):
    if await state.get_state():
        await m.answer("Iltimos, yuqoridagi tugmalardan birini bosing.")
    else:
        await m.answer(f"«{BTN_NEW}» tugmasini bosing.", reply_markup=main_menu(m.from_user.id))


@router.message()
async def stranger(m: Message):
    await m.answer("Bot faqat agentlar uchun. /start ni bosing.")


@router.errors()
async def on_error(event: ErrorEvent):
    log.exception("Ошибка при обработке: %s", event.exception)
    upd = event.update
    msg = upd.message or (upd.callback_query.message if upd.callback_query else None)
    if msg:
        try:
            await msg.answer("⚠️ Xatolik yuz berdi. Qaytadan urinib ko'ring.")
        except Exception:
            pass


async def main():
    if not BOT_TOKEN:
        raise SystemExit("В .env нет BOT_TOKEN")
    if not ADMIN_IDS:
        raise SystemExit("В .env нет ADMIN_IDS (ваш Telegram ID)")
    db.init()
    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    dp.callback_query.middleware(AntiDoubleClick())
    dp.include_router(router)
    log.info("Бот анкеты запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
