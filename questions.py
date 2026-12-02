# Тексты анкеты Savdo Daftar на двух языках (uz — узбекский латиницей, ru — русский).
# Язык выбирает агент в начале каждой анкеты. Итоги для руководителя — на русском (словарь RU внизу).

CHOOSE_LANG = "Tilni tanlang / Выберите язык:"
LANGS = {"uz": "🇺🇿 O'zbekcha", "ru": "🇷🇺 Русский"}

T = {
    "uz": {
        "INTRO": (
            "📝 <b>Yangi so'rovnoma</b>\n\n"
            "Sotuvchiga ayting:\n"
            "<i>«Assalomu alaykum! Biz savdogarlar uchun Telegram-bot tayyorlayapmiz. "
            "2 daqiqa vaqtingizni olsam bo'ladimi?»</i>\n\n"
            "Do'kon nomini yozing:"
        ),
        "ASK_SHOP": "Do'kon nomini matn bilan yozing:",
        "ASK_NAME": "Sotuvchining ismi:",
        "ASK_PHONE": "Sotuvchining telefon raqami (masalan: 90 123 45 67):",
        "BAD_PHONE": "⚠️ Raqam noto'g'ri. 9 ta raqam yozing, masalan: 90 123 45 67 — yoki «O'tkazib yuborish» tugmasini bosing.",
        "SKIP": "O'tkazib yuborish",
        "Q1": "1️⃣ Qarzlar, buyurtmalar va tovar qoldig'ini hozir qanday hisoblaysiz?",
        "Q1_OPTIONS": {"daftar": "📒 Daftarda", "excel": "📊 Excelda", "dastur": "💻 Dasturda"},
        "ASK_PROGRAM": "Qaysi dasturda? Nomini yozing:",
        "Q2": (
            "2️⃣ Hisob-kitobda sizga eng ko'p nima qiyinchilik tug'diradi?\n"
            "<i>Bir nechtasini belgilash mumkin, keyin «Tayyor ✅» ni bosing.</i>"
        ),
        "Q2_OPTIONS": {
            "qarz_eslash": "Kim qancha qarzdorligini eslab qolish",
            "qarz_undirish": "Qarzni o'z vaqtida undirish",
            "tovar_tugashi": "Qaysi tovar tugaganini bilish",
            "buyurtma": "Buyurtmalarni yozish va adashtirmaslik",
            "foyda": "Kunlik savdo va foydani hisoblash",
            "boshqa": "Boshqa",
        },
        "DONE": "Tayyor ✅",
        "ASK_OTHER": "Boshqa qanday qiyinchilik? Qisqa yozing:",
        "Q2_EMPTY": "Kamida bittasini belgilang.",
        "Q3": "3️⃣ Qarzni unutib qo'ygan yoki yo'qotgan holatlar bo'lganmi?",
        "Q3_OPTIONS": {"tez": "Ha, tez-tez", "bazan": "Ba'zan", "yoq": "Yo'q"},
        "Q4": "4️⃣ Telegramdan har kuni foydalanasizmi?",
        "Q4_OPTIONS": {"ha": "Ha", "yoq": "Yo'q"},
        "Q5": (
            "5️⃣ Sotuvchiga o'qib bering:\n\n"
            "<i>«Tasavvur qiling: Telegramdagi bot\n"
            "– kim qancha qarzdorligini saqlaydi va qarzni o'zi eslatadi,\n"
            "– tovar tugashidan oldin xabar beradi,\n"
            "– kun oxirida savdo va foydani ko'rsatadi.\n"
            "Daftar kerak emas, hammasi telefoningizda.\n"
            "Sizga shunday bot kerakmi?»</i>"
        ),
        "Q5_OPTIONS": {"juda": "Ha, juda kerak", "balki": "Balki", "kerak_emas": "Kerak emas"},
        "Q6": "6️⃣ Bunday bot uchun oyiga qancha to'lashga tayyorsiz?",
        "Q6_OPTIONS": {
            "bepul": "Faqat bepul bo'lsa",
            "50": "50 ming so'mgacha",
            "50_150": "50–150 ming so'm",
            "150": "150 ming so'mdan ko'p",
        },
        "Q7": "7️⃣ Botni 2 hafta bepul sinab ko'rasizmi?",
        "Q7_OPTIONS": {"ha": "Ha", "yoq": "Yo'q"},
        "CHECK": "Tekshiring:",
        "SAVE": "✅ Saqlash",
        "DROP": "❌ Bekor qilish",
        "SAVED": "✅ Saqlandi (№{n}).",
        "THANKS": "Sotuvchiga ayting: <i>«Rahmat! Bot tayyor bo'lganda Telegramda yozamiz.»</i>",
        "CANCELLED": "So'rovnoma bekor qilindi.",
        "PRESS_BUTTON": "Iltimos, yuqoridagi tugmalardan birini bosing.",
    },
    "ru": {
        "INTRO": (
            "📝 <b>Новая анкета</b>\n\n"
            "Скажите продавцу:\n"
            "<i>«Здравствуйте! Мы делаем Telegram-бота для продавцов. "
            "Можно 2 минуты вашего времени?»</i>\n\n"
            "Напишите название магазина:"
        ),
        "ASK_SHOP": "Напишите название магазина текстом:",
        "ASK_NAME": "Имя продавца:",
        "ASK_PHONE": "Телефон продавца (например: 90 123 45 67):",
        "BAD_PHONE": "⚠️ Неверный номер. Напишите 9 цифр, например: 90 123 45 67 — или нажмите «Пропустить».",
        "SKIP": "Пропустить",
        "Q1": "1️⃣ Как вы сейчас считаете долги, заказы и остатки товара?",
        "Q1_OPTIONS": {"daftar": "📒 В тетради", "excel": "📊 В Excel", "dastur": "💻 В программе"},
        "ASK_PROGRAM": "В какой программе? Напишите название:",
        "Q2": (
            "2️⃣ Что в учёте для вас труднее всего?\n"
            "<i>Можно отметить несколько, затем нажмите «Готово ✅».</i>"
        ),
        "Q2_OPTIONS": {
            "qarz_eslash": "Помнить, кто сколько должен",
            "qarz_undirish": "Вовремя забрать долг",
            "tovar_tugashi": "Знать, какой товар закончился",
            "buyurtma": "Записывать заказы и не путать",
            "foyda": "Считать дневную выручку и прибыль",
            "boshqa": "Другое",
        },
        "DONE": "Готово ✅",
        "ASK_OTHER": "Какая ещё трудность? Напишите коротко:",
        "Q2_EMPTY": "Отметьте хотя бы один вариант.",
        "Q3": "3️⃣ Бывало, что вы забывали или теряли долг?",
        "Q3_OPTIONS": {"tez": "Да, часто", "bazan": "Иногда", "yoq": "Нет"},
        "Q4": "4️⃣ Пользуетесь Telegram каждый день?",
        "Q4_OPTIONS": {"ha": "Да", "yoq": "Нет"},
        "Q5": (
            "5️⃣ Прочитайте продавцу:\n\n"
            "<i>«Представьте: бот в Telegram\n"
            "– хранит, кто сколько должен, и сам напоминает о долге,\n"
            "– предупреждает, что товар скоро закончится,\n"
            "– вечером показывает выручку и прибыль.\n"
            "Тетрадь не нужна, всё в вашем телефоне.\n"
            "Вам нужен такой бот?»</i>"
        ),
        "Q5_OPTIONS": {"juda": "Да, очень нужен", "balki": "Возможно", "kerak_emas": "Не нужен"},
        "Q6": "6️⃣ Сколько вы готовы платить за такого бота в месяц?",
        "Q6_OPTIONS": {
            "bepul": "Только если бесплатно",
            "50": "До 50 тыс. сум",
            "50_150": "50–150 тыс. сум",
            "150": "Больше 150 тыс. сум",
        },
        "Q7": "7️⃣ Попробуете бота 2 недели бесплатно?",
        "Q7_OPTIONS": {"ha": "Да", "yoq": "Нет"},
        "CHECK": "Проверьте:",
        "SAVE": "✅ Сохранить",
        "DROP": "❌ Отмена",
        "SAVED": "✅ Сохранено (№{n}).",
        "THANKS": "Скажите продавцу: <i>«Спасибо! Когда бот будет готов, мы напишем вам в Telegram.»</i>",
        "CANCELLED": "Анкета отменена.",
        "PRESS_BUTTON": "Пожалуйста, нажмите одну из кнопок выше.",
    },
}


def t(lang: str, key: str):
    """Текст на нужном языке (по умолчанию узбекский)."""
    return T.get(lang, T["uz"])[key]


# Короткие русские подписи для Excel и уведомлений руководителю
RU = {
    "q1": {"daftar": "Тетрадь", "excel": "Excel", "dastur": "Программа"},
    "q2": {
        "qarz_eslash": "Помнить, кто сколько должен",
        "qarz_undirish": "Вовремя забрать долг",
        "tovar_tugashi": "Знать, что закончилось",
        "buyurtma": "Записывать заказы",
        "foyda": "Считать выручку и прибыль",
        "boshqa": "Другое",
    },
    "q3": {"tez": "Часто", "bazan": "Иногда", "yoq": "Нет"},
    "q4": {"ha": "Да", "yoq": "Нет"},
    "q5": {"juda": "Да, очень нужен", "balki": "Возможно", "kerak_emas": "Не нужен"},
    "q6": {"bepul": "Только бесплатно", "50": "До 50 тыс.", "50_150": "50–150 тыс.", "150": "Больше 150 тыс."},
    "q7": {"ha": "Да", "yoq": "Нет"},
    "lang": {"uz": "Узбекский", "ru": "Русский"},
}
