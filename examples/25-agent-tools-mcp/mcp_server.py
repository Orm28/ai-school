from mcp.server.fastmcp import FastMCP
from tools_demo import lookup_book
mcp=FastMCP("school-library")
@mcp.tool()
def get_stock(book:str)->str:
    """Read demo book stock. Does not write data."""
    return lookup_book(book)
if __name__=="__main__":
    mcp.run(transport="stdio")
