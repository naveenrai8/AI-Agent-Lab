from langchain_core.language_models import BaseChatModel

from common.logger_wrapper import configure_logfire
from langchain.agents import create_agent
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage
from model_call_langchain.init_chat_model_api import get_chat_model
import os

logfire = configure_logfire()
logfire.instrument_httpx()


class UserInfo(BaseModel):
    """User information for a person"""

    name: str | None = Field(
        description="Name of the person which is full name including the sername",
        default=None,
    )
    first_name: str | None = Field(
        description="First name of the person. When person's name has more than two words then all the words but the last word are part of first name",
        default=None,
    )
    last_name: str | None = Field(
        description="Last name of the person. When person's name has more than two words than last word is the last name",
        default=None,
    )
    email: str = Field(description="Email id of the person")


def structured_output_pydantic(chat_model: BaseChatModel, query: str):
    agent = create_agent(
        model=chat_model,
        system_prompt="You are helpful assistance. Extract the User information from the user query",
        response_format=UserInfo,
    )

    user_info = agent.invoke({"messages": [HumanMessage(content=query)]})
    logfire.info("User Info", content=user_info)


if __name__ == "__main__":
    model = get_chat_model(
        input_model=str(os.getenv("AZURE_MODEL_NAME")),  # Azure deployment name
        model_provider="openai",  # not "azure_openai"
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    with logfire.span("Structured output using Pydantic"):
        structured_output_pydantic(
            model,
            "Ram is sending email from his email id which is ram@abc.com"
        )

    with logfire.span("Structured output using Pydantic"):
        structured_output_pydantic(
            model,
            "Ram Kumar is sending email from his email id which is ram_kumar@abc.com"
        )

    with logfire.span("Structured output using Pydantic"):
        structured_output_pydantic(
            model,
            "Ram Kumar Sharma is sending email from his email id which is ram_kumar_sharma@abc.com"
        )
