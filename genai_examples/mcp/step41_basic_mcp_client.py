import asyncio
import sys

from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "genai_examples.mcp.step42_multi_tool_mcp_server"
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

            # LIST AVAILABLE TOOLS

            tools = await session.list_tools()

            print("\nAVAILABLE TOOLS:\n")

            for tool in tools.tools:
                print(tool.name)

            # CALL TOOL

            result = await session.call_tool(
                "get_product_stock",
                {
                    "product_name": "headphones"
                }
            )

            print("\nTOOL RESULT:\n")

            print(result)


if __name__ == "__main__":
    asyncio.run(main())
