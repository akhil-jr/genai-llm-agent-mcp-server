"""MCP tools"""

from typing import Dict, Any
from datetime import datetime
from fastmcp import FastMCP


def order_details(order_id: str) -> Dict[str, Any]:
    """
    Returns details of the order including customer id.
    
    Args:
        order_id: The order ID to retrieve details for
        
    Returns:
        Dictionary containing order information
    """
    # Return the exact data structure as specified in requirements
    return {
        'product_name': 'samsung a35',
        'customer_id': 112,
        'purchase_date': '2023-10-30',
        'product_class': 'mobile_phone',
        'return_window': '10 days'
    }



def customer_details(customer_id: int) -> Dict[str, Any]:
    """
    Tool definition to check customer details including trust score.
    
    Args:
        customer_id: The customer ID to retrieve details for
        
    Returns:
        Dictionary containing customer information including trust score
    """
    # Return the exact data structure as specified in requirements
    return {
        'customer_name': 'goku',
        'customer_age': '25',
        'customer_email': 'test@mail.com',
        'phone': '12345',
        'trust_score': 10
    }



def create_mcp_server() -> FastMCP:
    """Create and configure the MCP server with all tools."""
    mcp = FastMCP("HTTP MCP Tools Server")
    
    # Add order details tool
    @mcp.tool
    def get_order_details(order_id: str) -> Dict[str, Any]:
        """Get order details by order ID."""
        return order_details(order_id)
    
    # Add customer details tool
    @mcp.tool
    def get_customer_details(customer_id: int) -> Dict[str, Any]:
        """Get customer details including trust score by customer ID."""
        return customer_details(customer_id)
    
    return mcp


def main():
    """Main entry point for the MCP server."""
    mcp = create_mcp_server()
    mcp.run()


if __name__ == "__main__":
    main()
