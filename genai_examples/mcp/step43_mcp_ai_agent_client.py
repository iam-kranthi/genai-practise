import asyncio
import json
import sys

from langchain_groq import ChatGroq

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters
from mcp.client.stdio import stdio_client

from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=api_key,
    temperature=0
)


def parse_json_response(content: str) -> dict:
    content = content.strip()

    if content.startswith("```"):
        content = content.removeprefix("```json").removeprefix("```").strip()
        content = content.removesuffix("```").strip()

    start = content.find("{")
    end = content.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(f"LLM did not return JSON: {content}")

    return json.loads(content[start:end + 1])


def resolve_references(arguments: dict, tool_results: dict) -> dict:
    resolved_arguments = {}

    for key, value in arguments.items():
        if isinstance(value, str) and value.startswith("{") and value.endswith("}"):
            result_key = value[1:-1]
            resolved_arguments[key] = tool_results.get(result_key, value)
        else:
            resolved_arguments[key] = value

    return resolved_arguments


async def main():
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "genai_examples.mcp.step44_commerce_diagnosis_mcp_server"
        ]
    )

    async with stdio_client(server_params) as (
        read_stream,
        write_stream
    ):
        async with ClientSession(
            read_stream,
            write_stream
        ) as session:
            await session.initialize()

            tools = await session.list_tools()

            tool_names = [
                tool.name
                for tool in tools.tools
            ]

            question = input("Enter your question?")

            planning_prompt = f"""
You are an AI MCP agent.

Available tools:
{tool_names}

User question:
{question}

Decide which tool or tools to use and their arguments.

Rules:
- Return ONLY valid JSON.
- Return a "tool_calls" list.
- For stage/prod comparison questions, call:
  1. get_stage_product_status with part_number
  2. get_prod_product_status with part_number
  3. compare_stage_prod with stage_data and prod_data
- Later tool calls can reference earlier results using {{result_name}}.

Example:
{{
  "tool_calls": [
    {{
      "name": "get_stage_product_status",
      "result_name": "stage_data",
      "arguments": {{
        "part_number": "MON789"
      }}
    }},
    {{
      "name": "get_prod_product_status",
      "result_name": "prod_data",
      "arguments": {{
        "part_number": "MON789"
      }}
    }},
    {{
      "name": "compare_stage_prod",
      "result_name": "comparison",
      "arguments": {{
        "stage_data": "{{stage_data}}",
        "prod_data": "{{prod_data}}"
      }}
    }}
  ]
}}
"""
            response = llm.invoke(
                planning_prompt
            )

            print("\nLLM Decision:\n")
            print(response.content)

            tool_decision = parse_json_response(
                response.content
            )

            if "tool_calls" in tool_decision:
                tool_calls = tool_decision["tool_calls"]
            else:
                tool_calls = [
                    {
                        "name": tool_decision["tool_name"],
                        "result_name": "result",
                        "arguments": tool_decision["arguments"]
                    }
                ]

            tool_results = {}

            for tool_call in tool_calls:
                tool_name = tool_call["name"]
                result_name = tool_call.get("result_name", tool_name)
                tool_args = resolve_references(
                    tool_call["arguments"],
                    tool_results
                )

                tool_result = await session.call_tool(
                    tool_name,
                    tool_args
                )

                tool_results[result_name] = str(tool_result)

            print("\nMCP Tool Results:\n")
            print(tool_results)

            final_prompt = f"""
User question:
{question}

Tools used:
{[tool_call["name"] for tool_call in tool_calls]}

Tool results:
{tool_results}

Generate final helpful answer.
"""

            final_response = llm.invoke(
                final_prompt
            )

            print("\nFINAL ANSWER:\n")
            print(final_response.content)


if __name__ == "__main__":
    asyncio.run(main())
