import os

from langchain.agents import create_agent
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import tool
from common.logger_wrapper import configure_logfire
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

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


def call_tools(model_name: BaseChatModel, query: HumanMessage):
    model = create_agent(
        model=model_name,
        tools=[get_weather],
        system_prompt=SystemMessage(
            content="You are an experience and helpful assistant."
        ),
    )
    response = model.invoke({"messages": [query]})
    final_message = response["messages"][-1]
    logfire.info("Final Response Content", content=final_message.content)


if __name__ == "__main__":
    with logfire.span("tools_Init_Chat_Model"):
        model = get_chat_model(
            input_model=str(os.getenv("AZURE_MODEL_NAME")),  # Azure deployment name
            model_provider="openai",  # not "azure_openai"
            base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
            api_key=os.environ["AZURE_OPENAI_API_KEY"],
        )
        call_tools(
            model, HumanMessage(content="Whats weather in Bengaluru")
        )
