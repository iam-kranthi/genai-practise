import asyncio
import sys

from langchain_groq import ChatGroq

from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters

from genai_examples.config import get_groq_api_key


api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=api_key,
    temperature=0
)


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

            question = input(
                "Enter your question: "
            )

            # STEP 1 — FIND PRODUCT

            find_result = await session.call_tool(
                "find_product",
                {
                    "search_text": question
                }
            )

            print("\nPRODUCT FOUND:\n")
            print(find_result)

            product_text = str(find_result)

            # SIMPLE PART NUMBER EXTRACTION

            if "LAP123" in product_text:
                part_number = "LAP123"

            elif "MOB456" in product_text:
                part_number = "MOB456"

            elif "MON789" in product_text:
                part_number = "MON789"

            else:
                print("Product not identified.")
                return

            # STEP 2 — GET STAGE STATUS

            stage_result = await session.call_tool(
                "get_stage_product_status",
                {
                    "part_number": part_number
                }
            )

            print("\nSTAGE STATUS:\n")
            print(stage_result)

            # STEP 3 — GET PROD STATUS

            prod_result = await session.call_tool(
                "get_prod_product_status",
                {
                    "part_number": part_number
                }
            )

            print("\nPROD STATUS:\n")
            print(prod_result)

            # STEP 4 — COMPARE

            compare_result = await session.call_tool(
                "compare_stage_prod",
                {
                    "stage_data": str(stage_result),
                    "prod_data": str(prod_result)
                }
            )

            print("\nCOMPARE RESULT:\n")
            print(compare_result)

            # STEP 5 — FINAL AI DIAGNOSIS

            diagnosis_prompt = f"""
You are an ecommerce production diagnosis AI.

User question:
{question}

Stage result:
{stage_result}

Production result:
{prod_result}

Comparison result:
{compare_result}

Generate:
- root cause
- business explanation
- recommended fix
"""

            final_response = llm.invoke(
                diagnosis_prompt
            )

            print("\nFINAL DIAGNOSIS:\n")
            print(final_response.content)


if __name__ == "__main__":
    asyncio.run(main())
