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

def get_embedding(text: str, model: str = "text-embedding-3-small") -> list[float]:
    text = text.replace("\n", " ")
    response = client.embeddings.create(
        input=text,
        model=model,
    )
    return response.data[0].embedding