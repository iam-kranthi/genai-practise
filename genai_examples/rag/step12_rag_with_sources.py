from pathlib import Path
from genai_examples.config import get_groq_api_key
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader

groq_api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

pdf_path = Path(__file__).resolve().parents[2] / "data" / "company_policy.pdf"

loader = PyPDFLoader(str(pdf_path))

documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    collection_name="Company_Policy"
)

question = input("Enter your question?")

semantic_search_results = vector_db.similarity_search(
    query=question,
    k=2
)

context = "\n".join(
    [doc.page_content for doc in semantic_search_results]
)

prompt = f"""
Answer the question using only the context below

Context:
{context}

Question:
{question}

"""

retrieved_docs = llm.invoke(prompt)

print(retrieved_docs)

for doc in semantic_search_results:
    print(doc.metadata)
