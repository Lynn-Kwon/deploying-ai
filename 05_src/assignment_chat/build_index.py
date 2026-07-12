import os
import chromadb
from embeddings import get_embedding

DOCS_DIR = os.path.join(os.path.dirname(__file__), "documents")
DB_PATH = os.path.join(os.path.dirname(__file__), "chroma_db")
COLLECTION_NAME = "assignment_docs"

def load_documents() -> list[tuple[str, str]]:
    docs = []
    for filename in os.listdir(DOCS_DIR):
        if not filename.lower().endswith((".txt", ".md")):
            continue
        path = os.path.join(DOCS_DIR, filename)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        docs.append((filename, text))
    return docs

def main():
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    docs = load_documents()
    ids = []
    texts = []
    embeddings = []

    for i, (filename, text) in enumerate(docs):
        doc_id = f"doc-{i}"
        ids.append(doc_id)
        texts.append(text)
        embeddings.append(get_embedding(text))

    if ids:
        collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
        )
        print(f"Indexed {len(ids)} documents into '{COLLECTION_NAME}' at {DB_PATH}")
    else:
        print("No documents found to index.")

if __name__ == "__main__":
    main()