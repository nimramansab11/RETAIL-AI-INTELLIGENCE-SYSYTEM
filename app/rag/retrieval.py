
import os
import re
from app.config import DOCUMENTS_DIR


def retrieve_serverless_documents(question, top_k=3):
    query_words = set(re.findall(r"[a-z0-9]+", question.lower()))
    results = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        document_words = set(
            re.findall(r"[a-z0-9]+", text.lower())
        )

        score = len(query_words & document_words)

        if score > 0:
            results.append({
                "text": text,
                "source": file_path.name,
                "score": score
            })

    results.sort(key=lambda item: item["score"], reverse=True)

    return [
        {"text": item["text"], "source": item["source"]}
        for item in results[:top_k]
    ]


def retrieve_documents(question, top_k=3):

    if os.getenv("VERCEL") == "1":
        return retrieve_serverless_documents(question, top_k)

    from app.rag.vector_store import collection
    from app.rag.embeddings import create_embeddings

    if collection.count() == 0:
        return []

    query_embedding = create_embeddings([question])

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )

    retrieved = []

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    for document, metadata in zip(documents, metadatas):
        retrieved.append({
            "text": document,
            "source": metadata.get("source", "Unknown")
        })

    return retrieved


def answer_policy_question(question):

    documents = retrieve_documents(question)

    if not documents:
        return {
            "answer": "No matching policy information was found.",
            "sources": []
        }

    context = "\n\n".join(
        f"Source: {doc['source']}\n{doc['text']}"
        for doc in documents
    )

    answer = (
        "Relevant policy information:\n\n"
        + context
        + "\n\nPlease review the cited policy documents."
    )

    return {
        "answer": answer,
        "sources": list(set(doc["source"] for doc in documents))
    }
