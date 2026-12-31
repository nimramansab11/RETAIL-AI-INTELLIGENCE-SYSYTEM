
from app.rag.document_loader import load_documents
from app.rag.chunking import chunk_documents
from app.rag.embeddings import create_embeddings
from app.rag.vector_store import store_chunks


def build_knowledge_base():

    documents = load_documents()

    if not documents:
        raise ValueError(
            "No documents found in the documents folder."
        )

    chunks = chunk_documents(documents)

    texts = [chunk["text"] for chunk in chunks]

    embeddings = create_embeddings(texts)

    total = store_chunks(chunks, embeddings)

    return {
        "documents_loaded": len(documents),
        "chunks_created": len(chunks),
        "chunks_stored": total
    }
