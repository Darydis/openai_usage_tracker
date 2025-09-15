from telegram import Bot
from .settings import get

bot = Bot(get()["REPORT_BOT_TOKEN"])
CHAT_ID = get()["REPORT_CHAT_ID"]

def send_donation_alert(username: str, amount_usd: float):
    """
    Call this from платежного веб‑хука.
    Example: send_donation_alert("alice", 5.00)
    """
    msg = f"💰 Донат от *{username}*: ${amount_usd:.2f}"
    bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode="Markdown")
