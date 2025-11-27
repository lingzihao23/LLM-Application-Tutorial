import asyncio
from fastmcp import Client as McpClient
import AIAgent
import json

async def main():
    client_http = McpClient("http://127.0.0.1:9095/mcp", auto_initialize=False)

    async with client_http:
        # Connection established, but not initialized yet
        print(f"Connected: {client_http.is_connected()}")
        print(f"Initialized: {client_http.initialize_result is not None}")  # False

        # Initialize manually with custom timeout
        result = await client_http.initialize(timeout=10.0)
        print(f"Server: {result.serverInfo.name}")

        # Now ready for operations
        tools = await client_http.list_tools()

        request = GenerateGetMySchedulesRequest(tools)

        if request == None or request["action"] == "" or request["action"] == None:
            print("Translation failed")
            return

        print("Translation complete " + json.dumps(request))

        response =  await client_http.call_tool(request["action"], request["parameters"])
        print("Successfully called API")
        print(response)



def GenerateWhoAmIRequest(tools) -> dict:
    prompt = "My user ID is 1234612, whats my name"
    print("Translating Prompt")
    return AIAgent.translatePrompt(prompt, tools)

def GenerateGetMySchedulesRequest(tools)  -> dict:
    prompt = "My user ID is 1234612, what are my plans"
    print("Translating Prompt")
    return AIAgent.translatePrompt(prompt, tools)

# Run the async main function
if __name__ == "__main__":
    asyncio.run(main())
