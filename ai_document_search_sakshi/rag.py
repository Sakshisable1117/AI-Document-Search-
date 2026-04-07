# rag.py
from retriever import retrieve_documents
from llm import generate_answer

def get_response(query):
    # Step 1: Retrieve documents
    docs = retrieve_documents(query)

    # Step 2: Generate answer
    answer = generate_answer(query, docs)

    return answer

