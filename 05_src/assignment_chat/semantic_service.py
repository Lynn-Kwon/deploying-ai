import os
import sys
from dotenv import load_dotenv
import chromadb

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

load_dotenv(os.path.join(SRC_DIR, ".env"), override=True)
load_dotenv(os.path.join(SRC_DIR, ".secrets"), override=True)

if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)

from utils.clients import get_client
from embeddings import get_embedding

DB_PATH = os.path.join(CURRENT_DIR, "chroma_db")
COLLECTION_NAME = "assignment_docs"

client = get_client()
chroma_client = chromadb.PersistentClient(path=DB_PATH)
collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

def semantic_search_answer(user_question: str) -> str:
    query_embedding = get_embedding(user_question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2,
    )

    retrieved_docs = results["documents"][0] if results["documents"] else []
    context = "\n\n".join(retrieved_docs)

    prompt = f"""
Answer the user's question using the dataset passages below.
If the dataset does not contain the answer, say that explicitly.

Dataset context:
{context}

User question:
{user_question}
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt,
    )

    return response.output_text
