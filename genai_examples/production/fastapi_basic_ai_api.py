from fastapi import FastAPI
from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key
from pydantic import BaseModel

groq_api_key=get_groq_api_key()

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

app = FastAPI(
    title="Chat API"
)

class RequestSchema(BaseModel):
    question:str

@app.post("/tech-ai")
def tech_ai(request: RequestSchema):
    prompt=f"""
You are a helpful technical AI assistant.
Answer the user question in a few clear sentences.
Question: {request.question}
"""
    response=llm.invoke(
        prompt
    )
    return {
        "question": request.question,
        "answer": response.content
    }