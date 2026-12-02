# Итоги анкеты: Excel-файл и короткая сводка для владельца.
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

import db
from questions import RU

QUESTIONS_RU = {
    "q2": "Что труднее всего",
    "q3": "Забывали/теряли долг",
    "q4": "Telegram каждый день",
    "q5": "Нужен ли бот",
    "q6": "Сколько готов платить",
    "q7": "Пробует 2 недели",
    "q1": "Как ведёт учёт",
}


def _ru(q: str, code: str) -> str:
    return RU[q].get(code, code)


def summary_text(rows: list[dict]) -> str:
    """Сводка в цифрах по всем анкетам."""
    n = len(rows)
    if n == 0:
        return "Анкет пока нет."
    lines = [f"📊 <b>Итоги анкеты</b>\nВсего анкет: <b>{n}</b>\n"]
    for q in ("q5", "q6", "q7", "q3", "q1", "q4", "q2"):
        if q == "q2":
            c = Counter(code for r in rows for code in r["q2"])
        else:
            c = Counter(r[q] for r in rows)
        lines.append(f"<b>{QUESTIONS_RU[q]}</b>")
        for code, cnt in c.most_common():
            lines.append(f"  • {_ru(q, code)} — {cnt} ({round(cnt * 100 / n)}%)")
        lines.append("")
    hot = [r for r in rows if r["q5"] == "juda" and r["q7"] == "ha"]
    lines.append(f"🔥 Готовы попробовать и «очень нужен»: <b>{len(hot)}</b>")
    return "\n".join(lines)


def build_excel(rows: list[dict], path: Path) -> Path:
    """Excel: лист «Анкеты» (все ответы) и лист «Сводка»."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Анкеты"
    head = ["№", "Дата", "Агент", "Магазин", "Продавец", "Телефон",
            "Как ведёт учёт", "Программа", "Что труднее всего", "Другое",
            "Забывали долг", "Telegram каждый день", "Нужен ли бот",
            "Сколько готов платить", "Пробует 2 недели", "Язык"]
    ws.append(head)
    for r in rows:
        ws.append([
            r["id"], r["created_at"], r["agent_name"], r["shop"], r["seller"], r["phone"],
            _ru("q1", r["q1"]), r["q1_program"],
            "; ".join(_ru("q2", c) for c in r["q2"]), r["q2_other"],
            _ru("q3", r["q3"]), _ru("q4", r["q4"]), _ru("q5", r["q5"]),
            _ru("q6", r["q6"]), _ru("q7", r["q7"]), _ru("lang", r.get("lang") or "uz"),
        ])
    bold, fill = Font(bold=True), PatternFill("solid", fgColor="DDEBF7")
    for cell in ws[1]:
        cell.font, cell.fill = bold, fill
    widths = [5, 17, 16, 22, 16, 15, 14, 14, 45, 20, 12, 12, 16, 18, 12, 11]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"

    s = wb.create_sheet("Сводка")
    n = len(rows)
    s.append(["Всего анкет", n])
    s["A1"].font = bold
    for q in ("q5", "q6", "q7", "q3", "q1", "q4", "q2"):
        s.append([])
        s.append([QUESTIONS_RU[q], "Кол-во", "%"])
        for cell in s[s.max_row]:
            cell.font, cell.fill = bold, fill
        if q == "q2":
            c = Counter(code for r in rows for code in r["q2"])
        else:
            c = Counter(r[q] for r in rows)
        for code, cnt in c.most_common():
            s.append([_ru(q, code), cnt, round(cnt * 100 / n) if n else 0])
    s.column_dimensions["A"].width = 32
    wb.save(path)
    return path
