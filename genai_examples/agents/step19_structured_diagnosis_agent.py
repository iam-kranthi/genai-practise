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
def get_product_price(product_name: str) -> str:
    """
    Get product price by name
    """
    product_price = {
        "mobile": "1200",
        "tv": "120",
        "laptop": "560",
        "headphones": "678",
        "monitor": "324"
    }

    return product_price.get(product_name.lower(), "Price not available")

@tool
def get_product_stock(product_name: str) -> str:
    """
    Get product stock by name
    """
    product_stock = {
        "mobile": "12 items available",
        "tv": "zero available",
        "laptop": "5 items available",
        "headphones": "2 items available",
        "monitor": "9 items available"
    }

    return product_stock.get(product_name.lower(), "Stock not available")

@tool
def get_product_available(product_name: str) -> str:
    """
    Get  catalog status of product.
    Check whether product is buyable, published and mark for delete.
    """
    catalog_status = {
        "mobile": {
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        },
        "tv": {
            "buyable": False,
            "published": True,
            "mark_for_delete": False
        },
        "laptop": {
            "buyable": True,
            "published": False,
            "mark_for_delete": False
        },
        "headphones": {
            "buyable": True,
            "published": True,
            "mark_for_delete": False
        },
        "monitor": {
            "buyable": True,
            "published": True,
            "mark_for_delete": True
        }
    }

    return str(
        catalog_status.get(
            product_name.lower(),
            "Catalog status not found"
        )
    )

def parse_json_response(content: str) -> dict:
    content = content.strip()

    if content.startswith("```"):
        content = content.removeprefix("```json").removeprefix("```").strip()
        content = content.removesuffix("```").strip()

    start = content.find("{")
    end = content.rfind("}")

    if start != -1 and end != -1:
        content = content[start:end + 1]

    return json.loads(content)


question = input("Enter your question?")

products = ["mobile", "tv", "laptop", "headphones", "monitor"]
product_name = next(
    (product for product in products if product in question.lower()),
    None
)

tools_response = []

if product_name:
    for tool_name, product_tool in [
        ("get_product_price", get_product_price),
        ("get_product_stock", get_product_stock),
        ("get_product_available", get_product_available),
    ]:
        tool_args = {"product_name": product_name}
        tool_result = product_tool.invoke(tool_args)
        tools_response.append(
            f"""
Tool: {tool_name}
Args: {tool_args}
Result: {tool_result}
"""
        )

response = llm.invoke(
    f"""
You are an ecommerce product diagnosis agent.

User question:
{question}

Tool results so far:
{"".join(tools_response)}

Rules:
- If product is not published, say product is not visible because it is unpublished.
- If product is not buyable, say product cannot be purchased because buyable is false.
- If product is marked for delete, say product is not sellable because it is marked for delete.
- If stock is zero or unavailable, say product is out of stock.
- If price is missing, say price is missing.
- Give final diagnosis using only the tool results shown above.

Return only valid JSON in this format:
{{
    "product_name": "",
    "is_sellable": true,
    "root_causes": [],
    "recommended_actions": []
}}

"""
)

json_data = parse_json_response(response.content)

print(json_data)
