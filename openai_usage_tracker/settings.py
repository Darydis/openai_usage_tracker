import os
from pathlib import Path
from functools import lru_cache
from dotenv import load_dotenv   # optional but handy

load_dotenv()

@lru_cache(1)
def get():
    return {
        # SQLite file; defaults to local folder “usage.db”
        "DB_PATH": Path(os.getenv("GPT_USAGE_DB", "usage.db")).expanduser(),

        # OpenAI / price
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "PRICE_PER_1K": float(os.getenv("GPT_PRICE_PER_1K", "0.007")),  # $/1k tokens

        # Telegram report bot
        "REPORT_BOT_TOKEN": os.getenv("REPORT_BOT_TOKEN"),
        "REPORT_CHAT_ID": int(os.getenv("REPORT_CHAT_ID", "0")),

        # Daily report
        "TOP_N": int(os.getenv("GPT_TOP_N", "5")),
    }
