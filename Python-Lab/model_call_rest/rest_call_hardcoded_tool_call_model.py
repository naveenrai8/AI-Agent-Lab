import os
import json
import requests

from common.logger_wrapper import configure_logfire

logfire = configure_logfire()
auth_token = str(os.environ.get("AZURE_OPENAI_API_KEY"))
endpoint = str(os.environ.get("AZURE_OPENAI_ENDPOINT"))
conversation = [
        {
            "role": "system",
            "content": "You are helpful travel assistant which answer user's query in "
                       "English only.",
        },
    ]

custom_tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get today's weather of the city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city",
                    },
                },
                "required": ["city"],
                "additionalProperties": False,
            },
            "strict": True,
        },
    },
]

def get_weather(city: str) -> str:
    return f"Its hot and humid today in {city}"

def chat():
    logfire.info("Chat endpoint: {}".format(endpoint))
    url = f"{endpoint}/chat/completions"
    payload = {
        "messages": conversation,
        "model": "gpt-5.4-nano",
        "max_completion_tokens": 2000,
        "reasoning_effort": "medium",
        "tools": custom_tools
    }
    headers = {
        "Authorization": f"Bearer {auth_token}",
    }
    print(payload)

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx/5xx status codes
        logfire.info(
            "Chat completed successfully: {status_code} - {content}",
            status_code=response.status_code,
            content=response.json(),
        )
        choice = response.json().get("choices", None)[0]
        if choice.get("message").get("tool_calls"):
            conversation.append(choice.get("message"))
            tc = choice.get("message").get("tool_calls")[0]
            logfire.info("Tool call: {name}", name=tc)
            tool_call_result = call_tool(tc)
            conversation.append({
                "role":"tool",
                "content": tool_call_result,
                "tool_call_id":tc.get('id')}
            )
            chat()
        else:
            message = choice.get("message")
            logfire.info("Reply from Model: {content}", content=message.get("content", None))
            conversation.append(message)
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")

def call_tool(tool_call):
    args = tool_call.get("function").get('arguments')
    name = tool_call.get("function").get('name')
    if "get_weather" == name:
        return get_weather(**json.loads(args))
    else:
        return "Tool not found"

if __name__ == "__main__":
    with logfire.span("rest_call_chat_model"):
        while True:
            user_query = input("--Type your question--:  ")
            if user_query == "exit":
                break
            conversation.append({"role": "user", "content": user_query})
            logfire.info("Conversation: {message}", message=conversation)
            chat()

