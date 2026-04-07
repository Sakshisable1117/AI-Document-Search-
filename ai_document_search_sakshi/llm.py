# llm.py

def generate_answer(query, docs):
    # simple response generation
    answer = "Based on documents:\n"

    for doc in docs:
        answer += "- " + doc + "\n"

    answer += "\nFinal Answer: This information is related to your query: " + query

    return answer
