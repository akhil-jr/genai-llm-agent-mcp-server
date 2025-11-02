from langchain_mcp_adapters.client import MultiServerMCPClient

async def load_mcp_tools_from_http():
    """initialise MCP client and connect to tools"""
    client = MultiServerMCPClient(
        {
            "my_http_server": {
                "transport": "streamable_http",
                "url": "http://127.0.0.1:8000/mcp", 
            }
        }
    )

    tools = await client.get_tools()
    
    return tools
    
