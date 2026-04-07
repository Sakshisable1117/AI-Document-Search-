from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS


# from langchain_openai import OpenAIEmbeddings

# ✅ USE OLLAMA EMBEDDINGS
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama

from langchain.chains import RetrievalQA


def create_rag():
    # 1️⃣ Load PDF
    loader = PyPDFLoader("data/docs.pdf")
    documents = loader.load()

    # 2️⃣ Split text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    docs = text_splitter.split_documents(documents)

    # 3️⃣ Embeddings (LOCAL 🔥)
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # 4️⃣ Vector DB
    vectorstore = FAISS.from_documents(docs, embeddings)

    # 5️⃣ LLM (LOCAL 🔥)
    llm = Ollama(model="llama3")

    # 6️⃣ RAG Chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )

    return qa_chain



qa_chain = create_rag()


def get_rag_answer(question: str) -> str:
    return qa_chain.run(question)