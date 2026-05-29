from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    api_key=api_key,
    model="llama-3.3-70b-versatile"
)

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
        },
        "MOB456": {
            "exists": False
        }
    }

    return str(prod_db.get(part_number.upper(), {"exists": False}))

tools = {
    "get_prod_product_status" : get_prod_product_status
}

tools_bind = llm.bind_tools(
    list(tools.values)
)

messages = [
    {
        "role":"system",
        "content":f"""
You are an ecommerce diagnosis memory agent.

You can remember previous conversation.

If user asks follow-up questions like:
- what was the issue again?
- what product were we checking?
- explain again

Use chat history to answer.

If product status is needed, call the available tool.
"""
    }
]


while True:
    question = input("\n User:")

    if question.lower() == 'exit':
        break

    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    response = tools_bind.invoke(messages)

    while response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            tool_function = tools.get(tool_name)

            if tool_function:
                tool_response = tool_function.invoke(tool_args)
            else:
                tool_response = "Tool not found."

            messages.append(
                {
                    "role": "assistant",
                    "content": f"Called tool {tool_name} with args {tool_args}"
                }
            )

            messages.append(
                {
                    "role": "user",
                    "content": f"Tool result from {tool_name}: {tool_response}"
                }
            )
        
        response = tools_bind.invoke(messages)

    print(response.content)

    messages.append(
        {
            "role": "assistant",
            "content": response.content
        }
    )

