from langchain_core.tools import tool
from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key

groq_api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)

@tool
def get_product_price(product_name: str) -> str:
    """
    Get product price by product name.
    """

    product_price = {
        "laptop":"1200",
        "mobile":"900",
        "headphones":"890",
        "watch":"1000"
    }

    return product_price.get(product_name.lower(), "Product not available.")

@tool
def get_product_stock(product_name: str) -> str:
    """
    Get product stock by product name
    """
    product_stock = {
        "laptop":"1",
        "mobile":"2",
        "headphones":"4",
        "watch":"1"
    }

    return product_stock.get(product_name.lower(), "No inventory found")

llm_with_tools = llm.bind_tools(
    [get_product_price,get_product_stock]
)


question = input("Enter your question?")

response = llm_with_tools.invoke(question)

if response.tool_calls:
    tool_call = response.tool_calls[0]

    tool_name = tool_call["name"]
    tool_args = tool_call["args"]

    print("Tool name:", tool_name)
    print("Tool args:", tool_args)

    if tool_name.lower() == 'get_product_price':
        tool_name = "get_product_price"
        tool_result = get_product_price.invoke(tool_args)
        
    elif tool_name.lower() == 'get_product_stock':
        tool_name = "get_product_stock"
        tool_result = get_product_stock.invoke(tool_args)
    else:
        tool_result = "No results found."

    print("Response", tool_result)

    llm_response = llm.invoke(
        f"""
User asked:
{question}

Tool used:
{tool_name}

Tool results:
{tool_result}

Give a clear final answer to the user.
        """
    )

    print(llm_response.content)

