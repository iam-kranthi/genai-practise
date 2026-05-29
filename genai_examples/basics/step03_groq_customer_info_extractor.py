import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

groq_api_key = os.getenv("GROQ_API_KEY")

customer_text = """
Customer John Smith says his order #7890 was not delivered.
He wants a refund.
"""

client = Groq(
    api_key=groq_api_key
)

json_response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role":"system",
            "content":"You extract structured data, Convert to JSON"
        },
        {
            "role":"user",
            "content":f"""
Extract this information:
-Customer Name
-Order_Number
-Issue
-Action

Customer text:
{customer_text}
Return only JSON in this format:
{{
  "customer_name": "",
  "order_number": "",
  "issue": "",
  "action_requested": ""
}}
"""
        }
    ]
)

print(json_response.choices[0].message.content)
