from langchain_groq import ChatGroq
from langchain_core.tools import tool
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=api_key,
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

    return str(
        stage_db.get(
            part_number.upper(),
            {"exists": False}
        )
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
        }
    }

    return str(
        prod_db.get(
            part_number.upper(),
            {"exists": False}
        )
    )


tools = {
    "get_stage_product_status": get_stage_product_status,
    "get_prod_product_status": get_prod_product_status
}

question = input("Enter your question: ")

# STEP 1 — Create Plan

planning_prompt = f"""
You are an ecommerce planning agent.

Create a step-by-step plan
to solve this user problem.

User question:
{question}

Return only numbered steps.
"""

plan_response = llm.invoke(
    planning_prompt
)

plan = plan_response.content


# STEP 2 — Execute Plan

messages = [
    {
        "role": "system",
        "content": f"""
You are an ecommerce execution agent.

Follow this plan:

{plan}

Execute steps carefully.
Use tools if needed.
"""
    },
    {
        "role": "user",
        "content": question
    }
]

llm_with_tools = llm.bind_tools(
    list(tools.values())
)

response = llm_with_tools.invoke(
    messages
)

while response.tool_calls:

    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]

        tool_args = tool_call["args"]

        tool_function = tools.get(tool_name)

        if tool_function:

            tool_result = tool_function.invoke(
                tool_args
            )

        else:
            tool_result = "Tool not found"

        messages.append(
            {
                "role": "assistant",
                "content": f"""
Tool called:
{tool_name}

Args:
{tool_args}
"""
            }
        )

        messages.append(
            {
                "role": "user",
                "content": f"""
Tool result:
{tool_result}
"""
            }
        )

    response = llm_with_tools.invoke(messages)

print("\nFINAL ANSWER:\n")
print(response.content)