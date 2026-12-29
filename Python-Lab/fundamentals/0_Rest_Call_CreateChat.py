import os
import requests

from common.logger_wrapper import configure_logfire

logfire = configure_logfire()

def chat(token: str, chat_endpoint: str):
    url = f"{chat_endpoint}/chat/completions"
    payload = {
        "messages": [
            {
                "role": "user",
                "content": "I am going to Paris, what should I see?"
            },
            {
                "role": "assistant",
                "content": "Paris, the capital of France, is known for its stunning architecture, art museums, historical landmarks, and romantic atmosphere. Here are some of the top attractions to see in Paris:\n\n1. The Eiffel Tower: The iconic Eiffel Tower is one of the most recognizable landmarks in the world and offers breathtaking views of the city.\n2. The Louvre Museum: The Louvre is one of the largest and most famous museums, housing an impressive collection of art and artifacts, including the Mona Lisa.\n3. Notre-Dame Cathedral: This beautiful cathedral is one of the most famous landmarks in Paris and is known for its Gothic architecture and stunning stained glass windows.\n\nThese are just a few of the many attractions that Paris has to offer. With so much to see and do, it is no wonder that Paris is one of the most popular tourist destinations in the world."
            },
            {
                "role": "user",
                "content": "What is so great about #1?"
            }
        ],
        "model": "gpt-5.4-nano",
        "max_completion_tokens": 274,
        "reasoning_effort": "medium"
    }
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
    auth_token = str(os.environ.get("AZURE_OPENAI_API_KEY"))
    endpoint = str(os.environ.get("AZURE_OPENAI_ENDPOINT"))
    chat(auth_token, endpoint)