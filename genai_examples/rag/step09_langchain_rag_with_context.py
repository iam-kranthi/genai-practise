import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    "MCP stands for Model Context Protocol.",
    "RAG means Retrieval-Augmented Generation.",
    "LangChain is a framework for GenAI applications.",
    "ChromaDB is a vector database."
]

vector_db = Chroma.from_texts(
    texts = documents,
    embedding = embedding_model
)

question = input("Enter query?")

retrieved_docs = vector_db.similarity_search(
    question,k=2
)

context = "\n".join(
    [doc.page_content for doc in retrieved_docs]
)

prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}
"""

llm_response = llm.invoke(prompt)

print("\nRetrieved Context:\n")
print(context)

print("\nAI Answer:\n")
print(llm_response.content)
