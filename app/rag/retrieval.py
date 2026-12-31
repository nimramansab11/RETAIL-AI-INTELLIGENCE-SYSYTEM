
from app.rag.vector_store import collection
from app.rag.embeddings import create_embeddings


def retrieve_documents(question, top_k=3):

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
            "answer": "Policy knowledge base is empty. Please index documents first.",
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
        "sources": list(set(
            doc["source"] for doc in documents
        ))
    }
