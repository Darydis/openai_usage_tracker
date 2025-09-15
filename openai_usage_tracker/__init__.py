"""
Public surface of the package.
Import gpt_request in your bots instead of openai.ChatCompletion.create.
"""

from .tracker import gpt_request             # noqa: F401
from .donations import send_donation_alert   # noqa: F401
