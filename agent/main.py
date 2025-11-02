"""
Langchain agent to read both form MCP server and Local tools and make decision
"""

import os
import asyncio
from datetime import datetime, date
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_core.callbacks import CallbackManager

from .callback_handler import APICallLogger
from .tools import approve_or_reject
from .mcp_client import load_mcp_tools_from_http

load_dotenv()

def print_section(content):
    print("="*60)
    print("\n")
    print(content)

def create_final_agent(mcp_tools):
    """Create the agent with Gemini"""

    callback_manager = CallbackManager(handlers=[APICallLogger()])
    
    # Check for API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable is required")
    
    # LLM Configuration
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=api_key,
        temperature=0.1,
        convert_system_message_to_human=True,
        callbacks=callback_manager
    )
    
    # System Prompt
    system_prompt = f"""You are an intelligent return decision agent. Use available tools to approve or reject product return requests.

Current date: {date.today()}

Follow this systematic approach. Use availabe tools to find required details:

1. Check if request is within return window
2. Check if customer trust score > 5
3. Use `approve_or_reject` tool for final decision

Decision Rules:
- APPROVE: Within return window AND trust score > 5
- REJECT: Outside return window OR trust score ≤ 5

IMPORTANT: You MUST use the tools - never make decisions without calling them first. Think step by step and use the tools systematically."""
    
    # Tools- adding tools from MCP server as well as local tools to get final list
    tools = [*mcp_tools, approve_or_reject]
    print_section(f"Tools loaded from local: {[tool.name for tool in tools if tool not in mcp_tools]}")
    
    # Create agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt
    )
    return agent


# ==================== EXECUTION ====================
async def run_agent_workflow(user_input: str):
    """Run the actual agent workflow"""
    
    print_section("LANGCHAIN AGENT")
    print(f"Input: {user_input}")
    
    #read mcp tools
    print_section("Reading form MCP")
    mcp_tools=await load_mcp_tools_from_http()
    print(f"Tools loaded from MCP: {[tool.name for tool in mcp_tools]}")

    # Create the agent
    agent = create_final_agent(mcp_tools)
    
    # Execute the agent
    print_section("AGENT EXECUTING...")
    result = await agent.ainvoke({"messages": [("human", user_input)]})
    
    print_section("FINAL RESULT:")
    print(result)
    
    return result


# ==================== MAIN ====================
async def main():
    """Main execution"""
    
    # Use default input for testing
    user_input = "i want to return order 123"
    
    # Run the agent
    await run_agent_workflow(user_input)


if __name__ == "__main__":
    asyncio.run(main())
    #await main()