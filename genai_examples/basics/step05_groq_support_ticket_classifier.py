import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing")

ticket = input("Enter your issue: ")

client_groq = Groq(api_key=groq_api_key)

response = client_groq.chat.completions.create(
    model="llama-3.3-70b-versatile",
    temperature=0,
    messages=[
        {
            "role": "system",
            "content": """
You are a customer support ticket classifier.

Allowed categories:
- payment
- refund
- technical_issue
- shipping
- account
- other

Allowed priorities:
- high
- medium
- low

Return only valid JSON.
"""
        },
        {
            "role": "user",
            "content": f"""
Analyze the customer issue and classify it.

User Issue:
{ticket}

Return JSON only in this format:
{{
    "category": "",
    "priority": ""
}}
"""
        }
    ]
)

result = response.choices[0].message.content

print("Raw AI Response:")
print(result)

data = json.loads(result)

print("\nParsed Output:")
print("Category:", data["category"])
print("Priority:", data["priority"])
