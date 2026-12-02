# База анкет Savdo Daftar (SQLite — один файл, ничего платного).
import json
import sqlite3
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Tashkent")
DB_PATH = Path(__file__).resolve().parent / "data" / "sorov.db"


def _conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init() -> None:
    """Создаёт таблицы, если их ещё нет."""
    with _conn() as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS agents (
                tg_id INTEGER PRIMARY KEY,
                name TEXT,
                added_at TEXT
            )"""
        )
        con.execute(
            """CREATE TABLE IF NOT EXISTS answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT,
                agent_id INTEGER,
                agent_name TEXT,
                shop TEXT,
                seller TEXT,
                phone TEXT,
                q1 TEXT, q1_program TEXT,
                q2 TEXT, q2_other TEXT,
                q3 TEXT, q4 TEXT, q5 TEXT, q6 TEXT, q7 TEXT
            )"""
        )
        # Язык анкеты (добавлен 02.12.2026): для старых баз дописываем столбец
        cols = [r[1] for r in con.execute("PRAGMA table_info(answers)").fetchall()]
        if "lang" not in cols:
            con.execute("ALTER TABLE answers ADD COLUMN lang TEXT DEFAULT 'uz'")


def now_str() -> str:
    return datetime.now(TZ).strftime("%d.%m.%Y %H:%M")


# ---------- Агенты ----------
def is_agent(tg_id: int) -> bool:
    with _conn() as con:
        return con.execute("SELECT 1 FROM agents WHERE tg_id=?", (tg_id,)).fetchone() is not None


def add_agent(tg_id: int, name: str) -> None:
    with _conn() as con:
        con.execute(
            "INSERT OR REPLACE INTO agents (tg_id, name, added_at) VALUES (?,?,?)",
            (tg_id, name, now_str()),
        )


def remove_agent(tg_id: int) -> bool:
    with _conn() as con:
        return con.execute("DELETE FROM agents WHERE tg_id=?", (tg_id,)).rowcount > 0


def list_agents() -> list[sqlite3.Row]:
    with _conn() as con:
        return con.execute("SELECT * FROM agents ORDER BY added_at").fetchall()


# ---------- Анкеты ----------
def save_answer(d: dict) -> int:
    """Сохраняет анкету, возвращает её номер."""
    with _conn() as con:
        cur = con.execute(
            """INSERT INTO answers (created_at, agent_id, agent_name, shop, seller, phone,
                   q1, q1_program, q2, q2_other, q3, q4, q5, q6, q7, lang)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                now_str(), d["agent_id"], d["agent_name"], d["shop"], d["seller"], d.get("phone", ""),
                d["q1"], d.get("q1_program", ""), json.dumps(d["q2"]), d.get("q2_other", ""),
                d["q3"], d["q4"], d["q5"], d["q6"], d["q7"], d.get("lang", "uz"),
            ),
        )
        return cur.lastrowid


def all_answers() -> list[dict]:
    with _conn() as con:
        rows = con.execute("SELECT * FROM answers ORDER BY id").fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["q2"] = json.loads(d["q2"] or "[]")
        out.append(d)
    return out
