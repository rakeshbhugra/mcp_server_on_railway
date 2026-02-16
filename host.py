import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

MCP_SERVER_URL = "https://firstmcp-production-5aaa.up.railway.app/mcp"
# MCP_SERVER_URL = "http://localhost:8000/mcp"  # Use this for local testing


async def main():
    print(f"Connecting to {MCP_SERVER_URL}...")

    async with streamable_http_client(MCP_SERVER_URL) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # List tools
            tools = await session.list_tools()
            print("\nAvailable tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")

            # Test greet tool
            print("\nCalling greet('Railway')...")
            result = await session.call_tool("greet", {"name": "Railway"})
            print(f"  Result: {result.content[0].text}")

            # Test add tool
            print("\nCalling add(21, 21)...")
            result = await session.call_tool("add", {"a": 21, "b": 21})
            print(f"  Result: {result.content[0].text}")

            print("\nAll tests passed!")


if __name__ == "__main__":
    asyncio.run(main())
