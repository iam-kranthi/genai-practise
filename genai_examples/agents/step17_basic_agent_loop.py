from genai_examples.config import get_groq_api_key
from langchain_groq import ChatGroq
from langchain_core.tools import tool

groq_api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

@tool
def get_product_price(productName: str) -> str:
    """
    Get product price by product name
    """
    productPrice = {
        "mobile":"1200",
        "tv":"120",
        "laptop":"560",
        "headphones":"678",
        "monitor":"324"
    }
    return productPrice.get(productName.lower(), "Product not available.")

@tool
def get_product_stock(productName: str) -> str:
    """
    Get product stock by product name
    """
    productStock = {
        "mobile":"12 items available",
        "tv":"zero available",
        "laptop":"5 items available",
        "headphones":"2 items available",
        "monitor":"9 items available"
    }
    return productStock.get(productName.lower(), "No inventory found.")

tools_list = llm.bind_tools(
    [get_product_price, get_product_stock]
)

question = input("Enter your question?")

response = tools_list.invoke(question)

tool_responses = []

while response.tool_calls:
    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        print(f"tool name {tool_name}")
        print(f"tool args {tool_args}")

        if tool_name == "get_product_price":
            tool_result = get_product_price.invoke(tool_args)
        
        elif tool_name == "get_product_stock":
            tool_result = get_product_stock.invoke(tool_args)

        else:
            tool_result = "Tool not found."

        tool_responses.append(
            f"""
Tool: {tool_name}
Args: {tool_args}
Result: {tool_result}
"""
        )

    response = tools_list.invoke(
        f"""
User question:
{question}

Tool results so far:
{"".join(tool_responses)}

If another tool is needed, call it.
If enough information is available, give the final answer.
"""
        )

print("\nFinal Answer:")
print(response.content)
