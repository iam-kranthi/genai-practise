from dotenv import load_dotenv
from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key

load_dotenv()

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=api_key,
    temperature=0
)

response = llm.invoke(
    "Explain LangSmith tracing in 5 bullet points."
)

print(response.content)
