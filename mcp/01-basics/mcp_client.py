

import asyncio
import os
from pathlib import Path

from langchain.mcp import MCPAdapter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.graph import add_messages
from langgraph.prebuilt import tools_condition, ToolNode
from langgraph.checkpoint.memory import InMemorySaver


# 1. LLM configuration
def create_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-3.6-flash",
        api_key=os.environ["GOOGLE_API_KEY"]
    )


# 2. Create LangGraph
def create_graph(tools):

    llm = create_llm()

    llm_with_tools = llm.bind_tools(tools)

    prompt_template = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful assistant that uses "
            "Wikipedia tools to answer questions."
        ),
        MessagesPlaceholder("messages")
    ])

    chat_llm = prompt_template | llm_with_tools

    # Async chat node
    async def chat_node(state: MessagesState):
        response = await chat_llm.ainvoke({
            "messages": state["messages"]
        })

        return {"messages": [response]}

    # Build graph
    graph = StateGraph(MessagesState)

    graph.add_node("chat_node", chat_node)
    graph.add_node("tool_node", ToolNode(tools=tools))

    graph.add_edge(START, "chat_node")

    graph.add_conditional_edges(
        "chat_node",
        tools_condition,
        {
            "tools": "tool_node",
            END: END
        }
    )

    graph.add_edge("tool_node", "chat_node")

    return graph.compile(
        checkpointer=InMemorySaver()
    )


# 3. Main application
async def main():

    # Connect to MCP server
    async with MCPAdapter(Path("mcp_server.py")) as adapter:

        # Discover MCP tools
        tools = await adapter.list_tools()

        print("Available MCP tools:")
        for tool in tools:
            print("-", tool.name)

        # Create LangGraph agent
        agent = create_graph(tools)

        print("\nWikipedia MCP agent is ready.")

        config = {
            "configurable": {
                "thread_id": "wiki-session"
            }
        }

        while True:

            user_input = (
                await asyncio.to_thread(input, "\nYou: ")
            ).strip()

            if user_input.lower() in {"exit", "quit", "q"}:
                break

            if not user_input:
                continue

            try:
                response = await agent.ainvoke(
                    {"messages": [("user", user_input)]},
                    config=config
                )

                final_message = response["messages"][-1]
                print("AI:", final_message.text)

            except Exception as e:
                print("Error:", e)


if __name__ == "__main__":
    asyncio.run(main())
