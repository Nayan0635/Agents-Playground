import asyncio
from dotenv import load_dotenv
from langchain.mcp import MCPAdapter
from langchain_groq import ChatGroq
# from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
load_dotenv()


async def main() -> None:
  model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0)

  # MCPAdapter accepts a URL, local script path, or config/FastMCP client
  async with MCPAdapter("http://localhost:8000/mcp") as adapter:
    tools = await adapter.list_tools()
    agent = create_agent(model, tools)
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3+5) X 12 ?"}]}
    )
    print(math_response["messages"][-1].content)
    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's weather in sagarbarh, west bengal, india ?"}]}
    )
    print(weather_response["messages"][-1].content)


if __name__ == "__main__":
  asyncio.run(main())