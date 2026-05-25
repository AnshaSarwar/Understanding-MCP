from mcp.server.fastmcp import FastMCP

# Create an MCP server instance
mcp = FastMCP("Hello Server")

@mcp.tool()
def hello(name: str) -> str:
    """Say hello to a given name."""
    return f"Hello {name}"

if __name__ == "__main__":
    # Run the server using stdio transport
    mcp.run()
