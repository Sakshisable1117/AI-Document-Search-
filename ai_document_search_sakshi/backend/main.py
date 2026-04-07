from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="AI Document Search Backend")

# Root endpoint
@app.get("/", response_class=JSONResponse)
def read_root():
    return JSONResponse(content={"message": "Backend running"}, indent=4)

# Sample search endpoint (replace with actual logic)
@app.get("/search", response_class=JSONResponse)
def search_documents(query: str):
    # Dummy response
    results = [
        {"doc_id": 1, "title": "Document 1", "snippet": "This is a snippet from document 1."},
        {"doc_id": 2, "title": "Document 2", "snippet": "This is a snippet from document 2."}
    ]
    # Filter results if query exists
    filtered = [r for r in results if query.lower() in r["title"].lower()]
    return JSONResponse(content={"query": query, "results": filtered}, indent=4)A