from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    api_key=api_key,
    model="llama-3.3-70b-versatile",
    temperature=0
)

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

tools = {
    "get_stage_product_status": get_stage_product_status,
    "get_prod_product_status": get_prod_product_status
}

llm_with_tools = llm.bind_tools(
    list(tools.values())
)

question = input("Enter your question?")

messages = [
    {
        "role": "system",
        "content": """
You are a ReAct ecommerce diagnosis agent.

Your process:
- Think about the problem
- Call tools if needed
- Observe tool results
- Continue reasoning
- Give final answer

Always explain your reasoning.
"""
    },
    {
        "role": "user",
        "content": question
    }
]

response = llm_with_tools.invoke(messages)

tools_responses = []
used_tools = set()

while response.tool_calls:
    for tool_call in response.tool_calls:
        
        tool_name = tool_call["name"]
        
        tool_args = tool_call["args"]
        tool_key = (tool_name, tuple(sorted(tool_args.items())))

        if tool_key in used_tools:
            continue

        used_tools.add(tool_key)

        tool_function = tools.get(tool_name)

        if tool_function:
            tool_response = tool_function.invoke(tool_args)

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
You are a ReAct ecommerce diagnosis agent.

User question:
{question}

Tool observations:
{"".join(tools_responses)}

Explain your reasoning and give the final answer using only the tool observations.
"""
    )

print(response.content)

