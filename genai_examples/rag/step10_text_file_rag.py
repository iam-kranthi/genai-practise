from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path

groq_api_key = get_groq_api_key()

llm = ChatGroq(
    api_key = groq_api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

file_path = Path(__file__).resolve().parents[2] / "data" / "company_policy.txt"

text = file_path.read_text(encoding="utf-8")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30
)

chunks = text_splitter.split_text(text)

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = Chroma.from_texts(
    texts=chunks,
    embedding=embedding,
    collection_name="company_policy"
)

user_query = input("Enter your query?")

retrieved_docs = vector_db.similarity_search(
    user_query,
    k=2
)

context = "\n".join(
    [doc.page_content for doc in retrieved_docs]
)

prompt = f"""
Answer the question from this context only

Context:
{context}

Question:
{user_query}

"""
llm_response = llm.invoke(prompt)

print(llm_response.content)
