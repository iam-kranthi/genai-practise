import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")
groq_client = Groq(
    api_key = groq_api_key
)

review = input("Enter product review.")

evaluate_resp = groq_client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role":"system",
            "content":"You are product reviewer."
        },
        {
            "role":"user",
            "content":f"""
Extract this information:
-Sentiment
-Reason

Customer text:
{review}
Return only JSON in this format:
{{
  "Sentiment": "",
  "Reason": ""
}}
"""
        }
    ]
)

print(evaluate_resp.choices[0].message.content)
