import streamlit as st
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

from genai_examples.config import get_groq_api_key

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader

st.title("Company Policy RAG Chatbot")

groq_api_key = get_groq_api_key()

pdf_path = Path(__file__).resolve().parents[2] / "data" / "company_policy.pdf"

loader = PyPDFLoader(str(pdf_path))
documents = loader.load()

llm = ChatGroq(
    api_key=groq_api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

embedding=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    collection_name="Company_Policy__Streamlit_Chatbot"
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

question = st.chat_input("Ask a question about company policy?")

if question:
    retrieved_docs = vector_db.similarity_search(
        query=question,
        k=2
    )

    context = "\n".join(
        [doc.page_content for doc in retrieved_docs]
    )

    history_text = "\n".join(st.session_state.chat_history)

    prompt = f"""
You are a helpful company policy assistant.

Use only the provided context and chat history.

Chat History:
{history_text}

Context:
{context}

Question:
{question}

If answer is not available in context, say:
"I don't know based on the provided context."
"""
    
    response = llm.invoke(prompt)

    st.session_state.chat_history.append(f"User: {question}")
    st.session_state.chat_history.append(f"AI:{response.content}")

for message in st.session_state.chat_history:
    if message.startswith("User:"):
        st.chat_message("user").write(
            message.replace("User:", "")
        )
    else:
        st.chat_message("assistant").write(
            message.replace("AI:", "")
        )

