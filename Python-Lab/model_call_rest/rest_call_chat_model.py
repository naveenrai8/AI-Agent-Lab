import os

import requests

from common.logger_wrapper import configure_logfire

logfire = configure_logfire()
conversation = [
        {
            "role": "system",
            "content": "You are helpful travel assistant which answer user's query in "
                       "English only.",
        },
    ]


def chat(token: str, chat_endpoint: str):
    logfire.info("Chat starting")
    logfire.info("Chat endpoint: {}".format(chat_endpoint))
    url = f"{chat_endpoint}/chat/completions"
    payload = {
        "messages": conversation,
        "model": "gpt-5.4-nano",
        "max_completion_tokens": 2000,
        "reasoning_effort": "medium",
    }
    headers = {
        "Authorization": f"Bearer {token}",
    }
    print(payload)

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx/5xx status codes
        print(response.status_code)
        print(response.json())
        logfire.info(
            "Chat completed successfully: {status_code} - {content}",
            status_code=response.status_code,
            content=response.json()["choices"][0]['message']["content"],
        )
        content = response.json()["choices"][0]["message"]["content"]
        conversation.append({"role": "assistant", "content": content})
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")


if __name__ == "__main__":

    auth_token = str(os.environ.get("AZURE_OPENAI_API_KEY"))
    endpoint = str(os.environ.get("AZURE_OPENAI_ENDPOINT"))
    with logfire.span("rest_call_chat_model"):
        while True:
            user_query = input("What do you want to do? ")
            if user_query == "exit":
                break
            conversation.append({"role": "user", "content": user_query})
            logfire.info("Conversation: {message}", message=conversation)
            chat(auth_token, endpoint)

