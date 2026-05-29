from pathlib import Path

from genai_examples.config import get_groq_api_key

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader

groq_api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

embedding = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

pdf_path = Path(__file__).resolve().parents[2] / "data" / "company_policy.pdf"

loader = PyPDFLoader(str(pdf_path))

documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(documents)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    collection_name="Company_Policy_Chatbot"
)

chat_history = []

while True:
    question = input("Enter your question?")

    if question.lower() == "exit":
        break

    retrieved_docs = vector_db.similarity_search(
        query=question,
        k=2
    )

    context = "\n".join(
        [doc.page_content for doc in retrieved_docs]
    )

    history_text = "\n".join(chat_history)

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

    print("\nAI:")
    print(response.content)

    chat_history.append(f"User: {question}")
    chat_history.append(f"AI: {response.content}")
