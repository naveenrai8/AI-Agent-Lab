import os

from langchain_core.language_models import BaseChatModel
from langchain_core.tools import tool
from common.logger_wrapper import configure_logfire
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from fundamentals.Model_InitChatModel_api import get_chat_model

logfire = configure_logfire()


@tool
def get_weather(city: str) -> str:
    """
    get_weather Fetch the weather of give city

    Args:
        city (str): Name of the city

    Returns:
        str: Returns the Weather of the city

    Raises:
        ValueError: None
    """
    return f"Its hot and humid in {city}"


def call_tools(chat_model: BaseChatModel, query: str):
    conversation = [
        SystemMessage(content="You are an experience and helpful assistant."),
        HumanMessage(content=query),
    ]
    model_with_tools = chat_model.bind_tools([get_weather])
    response = model_with_tools.invoke(conversation)
    conversation.append(response)
    logfire.info("Model Response", content=response)

    for tool in response.tool_calls:
        logfire.info("Tool_call", content=tool)
        if "get_weather" == tool["name"]:
            tool_response = get_weather.invoke(tool["args"])
            conversation.append(
                ToolMessage(content=tool_response, tool_call_id=tool["id"])
            )

    final_response = model.invoke(conversation)
    logfire.info("Final Response", content=final_response)
    print(final_response.content)


if __name__ == "__main__":
    with logfire.span("chat_model_tools"):
        model = get_chat_model(
            input_model=str(os.getenv("AZURE_MODEL_NAME")),  # Azure deployment name
            model_provider="openai",  # not "azure_openai"
            base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
            api_key=os.environ["AZURE_OPENAI_API_KEY"],
        )
        call_tools(model, "Whats weather in Bengaluru")
