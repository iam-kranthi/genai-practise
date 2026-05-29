from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key
import json

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key,
    temperature=0
)

@tool
def get_product_stage(product_name: str) -> str:
    """
    Get product data from Stage environment.
    """
    stage_db = {
        "laptop": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        },
        "mobile": {
            "exists": True,
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        }
    }

    return str(stage_db.get(product_name.lower(), {"exists": False}))
@tool
def get_product_production(product_name: str) -> str:
    """
    Get product data from Production environment.
    """
    prod_db = {
        "laptop": {
            "exists": True,
            "buyable": False,
            "published": True,
            "mark_for_delete": False
        },
        "mobile": {
            "exists": False
        }
    }

    return str(prod_db.get(product_name.lower(), {"exists": False}))

tools_binding = llm.bind_tools(
    [get_product_stage, get_product_production]
)

question = input("Enter your question?")


response = tools_binding.invoke(question)

print("response:",response)

tools_responses = []

if response.tool_calls:
    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        if tool_name == "get_product_stage":
            tool_response = get_product_stage.invoke(tool_args)
        
        elif tool_name == "get_product_production":
            tool_response = get_product_production.invoke(tool_args)

        else:
            tool_response = "Tool not found."

        tools_responses.append(
            f"""
Tool name:
{tool_name}

Tool response:
{tool_response}
"""
        )
    
response = llm.invoke(
    f"""
You are an ecommerce product diagnosis agent.

User question:
{question}

Tool results so far:
{"".join(tools_responses)}

Rules:
- If product exists in Stage but not in Production, root cause is missing in Production.
- If Production buyable is false, root cause is product is not buyable in Production.
- If Production published is false, root cause is product is not published in Production.
- If Production mark_for_delete is true, root cause is product is marked for delete in Production.
- Recommend clear business action.

Return only valid JSON in this format:
{{
  "product_name": "",
  "stage_exists": true,
  "production_exists": true,
  "issue_found": true,
  "root_causes": [],
  "recommended_actions": []
}}

"""
)

data = response.content
print(data)