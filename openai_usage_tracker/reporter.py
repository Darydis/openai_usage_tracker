import datetime, sqlite3
from telegram import Bot
from .settings import get

cfg = get()
DB_FILE = cfg["DB_PATH"]
bot = Bot(cfg["REPORT_BOT_TOKEN"])

SQL = """
SELECT username,
       SUM(total_tokens)      AS tokens,
       SUM(cost_usd)          AS cost
FROM api_usage
WHERE ts BETWEEN ? AND ?
GROUP BY username
ORDER BY cost DESC
LIMIT ?
"""

def build_message(rows, start):
    lines = [f"📊 *Отчёт за* {start:%Y-%m-%d}"]
    total_tokens = sum(r[1] for r in rows)
    total_cost   = sum(r[2] for r in rows)

    lines += [
        f"\n*Всего токенов:* {total_tokens:,}",
        f"*Себестоимость:* ${total_cost:.2f}\n",
        "*ТОП пользователей:*",
    ]
    for u,t,c in rows:
        lines.append(f"• {u} — {t:,} ток. / ${c:.2f}")
    return "\n".join(lines)

def main():
    today = datetime.date.today()
    start = datetime.datetime.combine(today, datetime.time.min)
    end   = start + datetime.timedelta(days=1)

    with sqlite3.connect(DB_FILE) as conn:
        rows = conn.execute(SQL, (start.isoformat(), end.isoformat(), cfg["TOP_N"])).fetchall()

    text = build_message(rows, start)
    bot.send_message(chat_id=cfg["REPORT_CHAT_ID"], text=text, parse_mode="Markdown")

if __name__ == "__main__":
    main()
