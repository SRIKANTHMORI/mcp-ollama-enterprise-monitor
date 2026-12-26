
import asyncio
import json
import sys
from pathlib import Path

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

SERVER_FILE = Path(__file__).with_name("server.py")


async def main():

    # Start the MCP server as a subprocess
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_FILE)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP connection
            await session.initialize()
            print("\nConnected to MCP Server!")

            # Discover available MCP tools
            tools_result = await session.list_tools()

            ollama_tools = []

            for tool in tools_result.tools:
                ollama_tools.append({
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.input_schema
                    }
                })

            print("\nAvailable MCP Tools:")
            for tool in tools_result.tools:
                print("-", tool.name)

            print("\nEnterprise System Monitoring Agent Ready!")
            print("Type 'exit' to quit.\n")

            async with httpx.AsyncClient(timeout=180.0) as client:

                while True:

                    question = input("\nYou: ").strip()

                    if question.lower() in ("exit", "quit"):
                        break

                    if not question:
                        continue

                    messages = [
                        {
                            "role": "system",
                            "content": (
                                "You are an Enterprise System Monitoring AI Agent. "
                                "You must use the available MCP tools whenever the "
                                "user asks for actual system information. "
                                "Never invent system metrics. "
                                "Explain tool results clearly."
                            )
                        },
                        {
                            "role": "user",
                            "content": question
                        }
                    ]

                    # Allow multiple tool calls if needed
                    for _ in range(5):

                        response = await client.post(
                            OLLAMA_URL,
                            json={
                                "model": MODEL,
                                "messages": messages,
                                "tools": ollama_tools,
                                "stream": False
                            }
                        )

                        response.raise_for_status()
                        data = response.json()

                        assistant_message = data["message"]
                        messages.append(assistant_message)

                        tool_calls = assistant_message.get("tool_calls", [])

                        if not tool_calls:
                            print("\nAI Agent:", assistant_message.get("content", ""))
                            break

                        # Execute each requested MCP tool
                        for tool_call in tool_calls:

                            function = tool_call["function"]
                            tool_name = function["name"]
                            arguments = function.get("arguments", {})

                            if isinstance(arguments, str):
                                arguments = json.loads(arguments)

                            print(f"\nCalling MCP Tool: {tool_name}")

                            result = await session.call_tool(
                                tool_name,
                                arguments=arguments
                            )

                            tool_output = "\n".join(
                                item.text
                                for item in result.content
                                if hasattr(item, "text")
                            )

                            if result.is_error:
                                tool_output = "MCP tool error: " + tool_output

                            print("MCP Result:", tool_output)

                            messages.append({
                                "role": "tool",
                                "content": tool_output
                            })

                    else:
                        print("\nMaximum tool-call iterations reached.")


if __name__ == "__main__":
    asyncio.run(main())
