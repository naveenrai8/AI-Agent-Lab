import os
import requests

from common.logger_wrapper import configure_logfire

logfire = configure_logfire()

def chat(messages: list[dict[str, str]], token: str, chat_endpoint: str):
    url = f"{chat_endpoint}/chat/completions"
    payload = {
        "messages": messages,
        "model": "gpt-5.4-nano",
        "max_completion_tokens": 274,
        "reasoning_effort": "medium"
    }
    print(payload)
    headers = {
        "Authorization": f"Bearer {token}"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx/5xx status codes
        print(f"Status: {response.status_code}")
        print(response.json())
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    message = [
            {
                "role": "user",
                "content": "I am going to Paris, what should I see?"
            }
        ]
    auth_token = str(os.environ.get("AZURE_OPENAI_API_KEY"))
    endpoint = str(os.environ.get("AZURE_OPENAI_ENDPOINT"))
    chat(message, auth_token, endpoint)