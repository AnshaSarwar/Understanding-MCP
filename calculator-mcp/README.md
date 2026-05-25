# Calculator MCP Server

This is a simple Model Context Protocol (MCP) server that provides basic arithmetic calculation tools. It exposes four core operations that LLMs can use to perform general math.

## Tools Provided

- `add(a: float, b: float) -> float`: Adds two numbers together.
- `subtract(a: float, b: float) -> float`: Subtracts the second number from the first.
- `multiply(a: float, b: float) -> float`: Multiplies two numbers.
- `divide(a: float, b: float) -> float`: Divides the first number by the second.

## Prerequisites

- Python 3.10 or higher recommended.

## Installation

1. Clone or navigate to this directory.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

*(This will install the `mcp` Python package, which includes `FastMCP`)*

## Running the Server

You can run the server directly (it will run using standard input/output by default, which is how MCP clients typically communicate with it):

```bash
python server.py
```

### Using MCP Inspector

To test the server interactively, you can use the MCP Inspector:

```bash
npx @modelcontextprotocol/inspector python server.py
```

## Adding to an MCP Client (e.g., Cursor)

To integrate this Calculator server into an MCP client like Cursor or Claude Desktop, you need to point it to your Python environment and the `server.py` file.

Add the following to your MCP configuration (e.g., in Cursor Settings -> MCP -> Add new MCP server):

- **Name**: `Calculator`
- **Command**: `python`
- **Arguments**: `[absolute/path/to/this/folder/server.py]`

*(Make sure to use the absolute path to `server.py` or the absolute path to your python executable if you are using a virtual environment).*
