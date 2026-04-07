# retriever.py

def retrieve_documents(query):
    # Dummy documents (example)
    documents = [
        "AI is artificial intelligence",
        "Machine learning is a subset of AI",
        "RAG combines retrieval and generation",
        "Vector database is used for semantic search"
    ]

    # simple search logic
    results = []
    for doc in documents:
        if query.lower() in doc.lower():
            results.append(doc)

    # if nothing found
    if not results:
        results.append("No relevant document found")

    return results