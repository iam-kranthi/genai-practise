from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key,
    temperature=0
)

@tool
def find_product(search_text: str) -> str:
    """
    Find product by part number or keyword.
    """

    product_master = {
        "LAP123": {
            "part_number": "LAP123",
            "name": "Laptop Pro 15"
        },
        "MOB456": {
            "part_number": "MOB456",
            "name": "Mobile X"
        },
        "MON789": {
            "part_number": "MON789",
            "name": "Monitor HD"
        }
    }

    search_text = search_text.upper()

    for part_number, product in product_master.items():
        if part_number in search_text:
            return str(product)

    return "Product not found"


@tool
def get_stage_product_status(part_number: str) -> str:
    """
    Get product status from Stage environment.
    """

    stage_db = {
        "LAP123": {
            "exists": True,
            "buyable": True,
            "published": True
        }
    }

    return str(stage_db.get(part_number.upper(), {"exists": False}))

@tool
def get_prod_product_status(part_number: str) -> str:
    """
    Get product status from Production environment.
    """

    prod_db = {
        "LAP123": {
            "exists": True,
            "buyable": False,
            "published": True
        }
    }

    return str(prod_db.get(part_number.upper(), {"exists": False}))

question = input("Enter your question?")

llm_with_tools = llm.bind_tools(
    [find_product, get_stage_product_status, get_prod_product_status]
)

prompt_message = [
    {
        "role":"system",
        "content":"""
You are an enterprise ecommerce diagnosis agent.

Your job:
- identify products
- check Stage environment
- check Production environment
- diagnose sellability issues

When enough information is available,
return only valid JSON.

JSON format:

{
  "part_number": "",
  "issue_found": true,
  "root_causes": [],
  "recommended_actions": []
}
"""
    },
    {
        "role":"user",
        "content":question
    }
]

response = llm_with_tools.invoke(prompt_message)

tools_responses = []

while response.tool_calls:
    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        if tool_name == "find_product":
            tool_response = find_product.invoke(tool_args)

        elif tool_name == "get_stage_product_status":
            tool_response = get_stage_product_status.invoke(tool_args)

        elif tool_name == "get_prod_product_status":
            tool_response = get_prod_product_status.invoke(tool_args)

        else:
            tool_response = "Tool not found."

        tools_responses.append(
            f"""
Tool: {tool_name}
Args: {tool_args}
Result: {tool_response}
"""
        )

    response = llm.invoke(
        f"""
User question:
{question}

Tool results:
{"".join(tools_responses)}

Return only valid JSON in this format:

{{
  "part_number": "",
  "issue_found": false,
  "root_causes": [],
  "recommended_actions": []
}}
"""
)

print(response.content)


        
