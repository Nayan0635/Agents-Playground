
from langchain_groq import ChatGroq
# Imports for LangChain with built-in MCP support
from langchain_core.tools import Tool
from langchain_core.runnables import RunnableConfig

# In langchain[mcp]>=1.4.0, you can import McpSyncHub or McpAsyncHub directly:
from langchain_mcp.tools import McpAsyncHub

# LangGraph's prebuilt React Agent is fully available
from langgraph.prebuilt import create_react_agent

from dotenv import load_dotenv
import asyncio

load_dotenv()


async def main():
  client = MultiServerMCPClient({
        "math":{
          "command": "python",
          "args" : ["server.py"], # Ensure correct absolute path]
          "transport" : "stdio"
      },

      "weather":{
        "url" : "http://localhost:8000/mcp", # Ensure server is running here
        "transport" : "streamable_http"
      }
  })
  
  import os
  os.getenv("GROQ_API_KEY")

  tools = await client.get_tools()
  model = ChatGroq(model = "model_name")
  agent = create_react_agent(model, tools)

  math_response = await agent.invoke(
    {"messages": [{"role" : "user", "content": "what's (3+5) X 12 ?"}]}
  )

  print("Math response: ", math_response["messages"][-1].content)

# print("Imports completed successfully within client.py!")

asyncio.run(main())


