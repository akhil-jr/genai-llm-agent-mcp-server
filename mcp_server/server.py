"""Main MCP server entry point."""

import os
import argparse
from .tools import create_mcp_server


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="HTTP MCP Tools Server")
    parser.add_argument(
        "--transport", 
        choices=["stdio", "http", "sse"], 
        default="http",
        help="Transport protocol to use (default: http)"
    )
    parser.add_argument(
        "--host", 
        default="127.0.0.1",
        help="Host to bind HTTP/SSE server to (default: 127.0.0.1)"
    )
    parser.add_argument(
        "--port", 
        type=int, 
        default=8000,
        help="Port to bind HTTP/SSE server to (default: 8000)"
    )
    parser.add_argument(
        "--path", 
        default="/mcp",
        help="Path for HTTP/SSE endpoint (default: /mcp)"
    )
    return parser.parse_args()


def main():
    """Main entry point for the MCP server."""
    args = parse_args()
    
    # Create the MCP server
    mcp = create_mcp_server()
    
    # Run the server with the specified transport
    if args.transport == "stdio":
        mcp.run(transport="stdio")
    elif args.transport == "http":
        mcp.run(transport="http", host=args.host, port=args.port, path=args.path)
    elif args.transport == "sse":
        mcp.run(transport="sse", host=args.host, port=args.port)
    else:
        raise ValueError(f"Unsupported transport: {args.transport}")


if __name__ == "__main__":
    main()
