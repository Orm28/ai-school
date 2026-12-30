import asyncio,sys
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def main():
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("mcp_server.py"))])
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            tools=await session.list_tools()
            print([t.name for t in tools.tools])
            result=await session.call_tool("get_stock",{"book":"moon"})
            print(result.content)
asyncio.run(main())
