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
    "get_prod_product_status": get_prod_product_status
}

llm_with_tools = llm.bind_tools(
    list(tools.values())
)

question = input("Enter your question: ")

messages = [
    {
        "role": "system",
        "content": """
You are an ecommerce diagnosis agent.

Solve the problem carefully.
Use tools if needed.
"""
    },
    {
        "role": "user",
        "content": question
    }
]

response = llm_with_tools.invoke(messages)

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

initial_answer = response.content

print("\nINITIAL ANSWER:\n")
print(initial_answer)

# REFLECTION STEP

reflection_prompt = f"""
You are a senior AI reviewer.

Review this diagnosis answer carefully.

Question:
{question}

Answer:
{initial_answer}

Check:
- Is reasoning correct?
- Is anything missing?
- Is diagnosis clear?
- Can answer be improved?

If answer is good:
say "ANSWER IS GOOD"

Otherwise:
provide improved answer.
"""

reflection_response = llm.invoke(
    reflection_prompt
)

print("\nREFLECTION:\n")
print(reflection_response.content)