import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

reason = input("What is the reason?")

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY is not set. Check that .env exists in the project root.")


client = Groq(
    api_key=groq_api_key
)

chat_completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role":"system",
            "content":"You are a propessional email writing assistant. Write clear, polite and professional emails."
        },
        {
            "role":"user",
            "content":reason
        }
    ]
)

print(chat_completion.choices[0].message.content)
