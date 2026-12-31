
import chromadb
from app.config import CHROMA_DIR, COLLECTION_NAME

client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def store_chunks(chunks, embeddings):

    if not chunks:
        return 0

    ids = [f"policy_{i}" for i in range(len(chunks))]

    collection.upsert(
        ids=ids,
        documents=[item["text"] for item in chunks],
        embeddings=embeddings,
        metadatas=[
            {"source": item["source"]}
            for item in chunks
        ]
    )

    return len(chunks)
