import os

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import tool
from common.logger_wrapper import configure_logfire
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage,
    AIMessage,
    BaseMessage,
)

from model_call_langchain.init_chat_model_api import get_chat_model

logfire = configure_logfire()


@tool
def get_weather(city: str) -> str:
    """
    get_weather Fetch the weather of give city

    Args:
        city (str): Name of the city

    Returns:
        undefined: Returns the Weather

    Raises:
        ValueError: None
    """
    return f"Its hot and humid in {city}"


def call_tools_using_init_chat_model(model_name: BaseChatModel, query: str):
    conversation: list[BaseMessage] = [
        SystemMessage(content="You are an experience and helpful assistant."),
        HumanMessage(content=query),
    ]
    model_with_tools = model_name.bind_tools([get_weather])
    response = model_with_tools.invoke(conversation)
    logfire.info("Model with tools", content=response)
    # Add the AIMessage (response from the model) in the conversation history
    conversation.append(response)

    for tool_call in response.tool_calls:
        logfire.info(f"Tool call {tool_call['name']}", content=tool_call)
        if "get_weather" == tool_call["name"]:
            tool_response = get_weather.invoke(tool_call["args"])
            # add the ToolMessage (response of the tool call) in the conversation history
            conversation.append(
                ToolMessage(content=tool_response, tool_call_id=tool_call["id"])
            )

    final_response = model_with_tools.invoke(conversation)
    logfire.info("Final Response", content=final_response)
    logfire.info("Final Response Content", content=final_response.content)

def call_tools_using_chat_model(chat_model: BaseChatModel, query: str):
    conversation: list[BaseMessage] = [
        SystemMessage(content="You are an experience and helpful assistant."),
        HumanMessage(content=query),
    ]
    model_with_tools = chat_model.bind_tools([get_weather])
    response = model_with_tools.invoke(conversation)
    conversation.append(response)
    logfire.info("Model Response", content=response)

    for tool_call in response.tool_calls:
        logfire.info("Tool_call", content=tool_call)
        if "get_weather" == tool_call["name"]:
            tool_response = get_weather.invoke(tool_call["args"])
            print(tool_response)
            conversation.append(
                ToolMessage(content=tool_response, tool_call_id=tool_call["id"])
            )

    final_response = chat_model.invoke(conversation)
    logfire.info("Final Response", content=final_response)
    print(final_response.content)

if __name__ == "__main__":
    user_query = "Whats weather in Bengaluru"
    model = get_chat_model(
        input_model=str(os.getenv("AZURE_MODEL_NAME")),  # Azure deployment name
        model_provider="openai",  # not "azure_openai"
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    with logfire.span("call_tools_using_init_chat_model"):
        call_tools_using_init_chat_model(model, query=user_query)

    with logfire.span("call_tools_using_chat_model"):
        call_tools_using_chat_model(model, query=user_query)