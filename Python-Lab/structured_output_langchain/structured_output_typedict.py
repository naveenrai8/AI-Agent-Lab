import os

from langchain_core.language_models import BaseChatModel

from common.logger_wrapper import configure_logfire
from langchain.agents import create_agent
from typing_extensions import TypedDict, Annotated
from langchain_core.messages import HumanMessage

from fundamentals.Model_InitChatModel_api import get_chat_model

logfire = configure_logfire()
logfire.instrument_httpx()


class UserInfo(TypedDict):
    """User information for a person"""

    name: Annotated[
        str, ..., "Name of the person which is full name including the sername"
    ]
    first_name: Annotated[
        str,
        ...,
        "First name of the person. When person's name has more than two words then all the words but the last word are part of first name",
    ]
    last_name: Annotated[
        str,
        ...,
        "Last name of the person. When person's name has more than two words than last word is the last name",
    ]
    email: Annotated[str, ..., "Email id of the person"]


def structured_output_typedict(chat_model: BaseChatModel, query: str):
    agent = create_agent(
        model=chat_model,
        system_prompt="You are helpful assistance. Extract the User information from the user query",
        response_format=UserInfo,
    )

    user_info = agent.invoke({"messages": [HumanMessage(content=query)]})
    logfire.info("User Info", content=user_info)


if __name__ == "__main__":
    model = get_chat_model(
        input_model=str(os.getenv("AZURE_MODEL_NAME")),
        model_provider="openai",  # not "azure_openai"
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    with logfire.span("Structured output using Pydantic"):
        structured_output_typedict(
            model,
            "Ram is sending email from his email id which is ram@abc.com"
        )

    with logfire.span("Structured output using Pydantic"):
        structured_output_typedict(
            model,
            "Ram Kumar is sending email from his email id which is ram_kumar@abc.com"
        )

    with logfire.span("Structured output using Pydantic"):
        structured_output_typedict(
            model,
            "Ram Kumar Sharma is sending email from his email id which is ram_kumar_sharma@abc.com"
        )
