import os

from langchain_core.language_models import BaseChatModel

from common.logger_wrapper import configure_logfire

logfire = configure_logfire()


def init_azure_openai_model() -> BaseChatModel:
    global logfire
    logfire.instrument_openai()

    from langchain_openai import ChatOpenAI
    openai_model = ChatOpenAI(
        model=os.getenv("AZURE_MODEL_NAME"),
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
