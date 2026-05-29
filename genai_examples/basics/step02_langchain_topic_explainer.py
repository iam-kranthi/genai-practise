import os
import json
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")

client = ChatGroq(
    api_key = groq_api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

user_topic = input("Enter your topic.")

prompt = ChatPromptTemplate.from_template(
"Explain clearly in few lines about the user topic: {user_topic}"
)

chain = prompt | client

response = chain.invoke(
    {
        "user_topic":user_topic
    }
)
print("AI Response: \n")
print(response.content)
