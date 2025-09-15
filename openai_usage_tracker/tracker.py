import openai, time
from .settings import get
from .db import connection

openai.api_key = get()["OPENAI_API_KEY"]
PRICE = get()["PRICE_PER_1K"] / 1000  # $ / токен

def gpt_request(username: str, **kwargs):
    """
    Drop‑in replacement for openai.ChatCompletion.create.
    Saves usage stats to SQLite.
    """
    t0 = time.perf_counter()
    resp = openai.ChatCompletion.create(**kwargs)
    t1 = time.perf_counter()

    u = resp.usage          # prompt_tokens, completion_tokens, total_tokens
    cost = u.total_tokens * PRICE

    # persist
    with connection() as conn:
        conn.execute(
            """INSERT INTO api_usage
               (username, prompt_tokens, completion_tokens,
                total_tokens, cost_usd)
               VALUES (?,?,?,?,?)""",
            (username, u.prompt_tokens, u.completion_tokens, u.total_tokens, cost),
        )

    # simple console log for debugging
    print(f"[GPT] {username}: {u.total_tokens} tokens (${cost:.4f}) in {t1 - t0:.2f}s")
    return resp
