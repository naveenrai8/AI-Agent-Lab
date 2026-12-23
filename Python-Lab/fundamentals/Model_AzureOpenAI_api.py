from dotenv import load_dotenv
from common.load_env import load_env_variables
from common.logger_wrapper import configure_logfire

from langchain_core.language_models import BaseChatModel


import os

logfire = configure_logfire()


def init_azure_openai_model() -> BaseChatModel:
    global logfire
    logfire.instrument_openai()

    from langchain_openai import ChatOpenAI

    openai_model = ChatOpenAI(
        model_name="gpt-5.4-nano",
        base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY")
    )
    return openai_model

def inference_azure_openai(model: BaseChatModel, query: str):
    return model.invoke(query)


if __name__ == "__main__":
    with logfire.span("AzureOpenAI"):
        model = init_azure_openai_model()
        response = inference_azure_openai(model=model, query="Where is India?")
        response.pretty_print()
