"""Discover and call the MCP server tools over stdio."""
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server = Path(__file__).resolve().parent / 'hsk_mcp_server.py'
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            print('工具列表:', [tool.name for tool in tools.tools])
            for name, arguments in [
                ('hsk_level', {'word': '把'}),
                ('list_by_level', {'level': '3'}),
                ('count_by_level', {'level': '3'}),
            ]:
                result = await session.call_tool(name, arguments)
                print(name, '=>', ' | '.join(getattr(x, 'text', str(x)) for x in result.content))


if __name__ == '__main__':
    asyncio.run(main())
