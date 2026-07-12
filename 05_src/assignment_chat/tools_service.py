import os
import sys
from dotenv import load_dotenv

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

load_dotenv(os.path.join(SRC_DIR, ".env"), override=True)
load_dotenv(os.path.join(SRC_DIR, ".secrets"), override=True)

if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)

from utils.clients import get_client


client = get_client()


def web_search_answer(user_question: str) -> str:
    """
    General knowledge / web-style questions.
    This is separate from your notes (semantic search) and weather API.
    """

    system_prompt = """
You are a helpful study assistant.
Answer general questions using your broad knowledge and, when needed,
up-to-date information from the web (if available in this environment).
Be concise (3–5 sentences) and clear.
If you are not confident, say so honestly.
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_question},
        ],
    )

    return response.output_text