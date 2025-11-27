import openai
import json
import re

openai.api_base = "http://localhost:1234/v1"  # LM Studio local API
openai.api_key = "unused"


def translatePrompt(user_prompt, tools) -> dict:
    # 2️⃣ Build prompt
    system_prompt = f"""
    You are an AI Agent. You are responsible of transforming user prompts into structured JSON.
    The action must match the MCP server's available tools. 
    
    Return Strictly Only Json Strings.
    Return null values if you are unsure what should you do.
    Return JSON in this format: 
    {{
        "action": "<tool_name>",    
        "parameters": {{}}          
    }}
    
    User Prompt:
    {user_prompt}
    
    Tools:
    {tools}
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    print(system_prompt)

    response = openai.ChatCompletion.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        max_tokens=300,
        temperature=0
    )
    if response is None:
        return {}

    match = re.search(r'({.*})',  response['choices'][0]['message']['content'], re.DOTALL)
    if match:
        return json.loads(match.group(1))
    else:
        return {"action": None, "parameters": {}}
