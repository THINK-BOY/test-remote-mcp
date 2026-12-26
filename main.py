from fastmcp import FastMCP
import random
import json

mcp=FastMCP(
    "Simple calculator server"
)

@mcp.tool
def add(a:int, b:int) -> int:
    return a+b

@mcp.tool
def random_number(min_val=1, max_val=100)->int:
    return random.randint(min_val,max_val)

@mcp.resource("info://server")
def server_info()->str:
    """get information about the server"""

    info={
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tool",
        "tools": ["add", "random_number"],
        "author": "sugata"

    }
    return json.dump(info,indent=2)

if __name__=="__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    