
def chunk_documents(documents, chunk_size=1000, overlap=150):

    chunks = []

    for document in documents:
        text = document["text"]
        source = document["source"]

        start = 0

        while start < len(text):
            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "text": chunk_text,
                    "source": source
                })

            if end >= len(text):
                break

            start = end - overlap

    return chunks
