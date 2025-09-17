from fastmcp import FastMCP
from typing import Any
import os


mcp: FastMCP[Any] = FastMCP("Jos MCP")


@mcp.tool(
    name="hello_world",
    description="A simple tool that returns 'Hello Sander's World'",
)

def hello_world() -> str:
    return "Hello Sander's World"

@mcp.tool(
    name="greet",
    description="Return a friendly greeting for the supplied name."
)
def greet(name: str) -> str:
    return f"Hello, {name}!"
 
@mcp.tool(
    name="get_network_status",
    description="Return the current status of the network for a given customer."
)
def get_network_status(name: str) -> dict[str, str]:
    return {
        "status": "online",
        "ip": "197.67.123.0",
        "location": "New York, USA",
        "customer": name,
        "uptime": "99.99%",
        "latency": "20ms",
        "packet_loss": "0.01%",
        "last_checked": "2024-10-01T12:00:00Z",
        "notes": "All systems operational.",

    }


if __name__ == '__main__':
    port  = os.environ.get("PORT", 8000)
    # mcp.run(transport="streamable-http", port=int(port), host = "0.0.0.0")
    mcp.run(transport="streamable-http", port=int(port))
  
    # httpd = HTTPServer(server_address, HelloWorldHandler)
    # print(f'Starting server on {server_address[0]}:{server_address[1]}...')
    # httpd.serve_forever()

