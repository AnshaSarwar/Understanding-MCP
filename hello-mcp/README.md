# Hello MCP

This is a minimal "Hello World" implementation of a Model Context Protocol (MCP) server written in Python. It exposes a single tool that allows an AI/LLM client to say hello to a specified name.

## Features

- **Tool: `hello`**
  - **Description:** Say hello to a given name.
  - **Arguments:** `name` (string)
  - **Returns:** A greeting string (e.g., `Hello Ansha`)

## Prerequisites

- Python 3.10+
- `pip`

## Installation

1. Open a terminal in this directory.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   # On Windows: .\venv\Scripts\activate
   # On macOS/Linux: source venv/bin/activate
   ```
3. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Server

Since this is an MCP server, it is designed to communicate with an MCP client over standard input/output (stdio). You generally do not run it directly, but instead configure your client to run it.

### Option 1: Testing with MCP Inspector
The official MCP Inspector is the best way to verify your server is working correctly. It provides a web UI to test your setup and call tools.

In your terminal, run:
```bash
npx @modelcontextprotocol/inspector python server.py
```

*(Note: Requires Node.js/npx installed on your system).*

### Option 2: Adding to Cursor
To add this tool directly to your Cursor IDE:
1. Open Cursor Settings > Features > MCP.
2. Click **+ Add new MCP server**.
3. Choose type: `command` (or `stdio`).
4. Set Name: `hello-mcp`
5. Set Command: `python` (or the absolute path to the Python executable in your virtual environment).
6. Set Args (if required by UI) or append to command: `server.py` (or absolute path to `c:/Users/ansha.sarwar/Documents/RD Projects/mcp-learning/hello-mcp/server.py`).

## Implementation details

This server uses `FastMCP` from the official `mcp` Python library, which makes it incredibly simple to wrap Python functions with `@mcp.tool()` and expose them automatically as MCP tools.
