from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key

groq_ai_key = get_groq_api_key()


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_ai_key,
    temperature=0
)

@tool
def get_product_price(product_name: str) -> str:
    """
    Get product price by product name.
    """

    product_prices = {
        "laptop" : "$ 1200",
        "mobile" : "$ 500",
        "headphones" : "$ 200"
    }

    return product_prices.get(product_name.lower(), "product not available")

llm_with_tools = llm.bind_tools(
    [get_product_price]
)

question = input("Ask your question?")

response = llm_with_tools.invoke(question)

if response.tool_calls:
    tool_call = response.tool_calls[0]

    tool_name = tool_call["name"]
    tool_args = tool_call["args"]

    print("\nTool Name:")
    print(tool_name)

    print("\nTool Args:")
    print(tool_args)

    if tool_name == "get_product_price":
        tool_result = get_product_price.invoke(tool_args)

        print("\nTool Result:")
        print(tool_result)

        final_response = llm.invoke(
            f"""
User asked:
{question}

Tool used:
{tool_name}

Tool result:
{tool_result}

Now give a clear final answer to the user.
"""
        )

        print("\nFinal AI Answer:")
        print(final_response.content)
else:
    print(response.content)