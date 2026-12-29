from langchain.chat_models import init_chat_model, BaseChatModel
from common.logger_wrapper import configure_logfire
import os

logfire = configure_logfire()


def get_chat_model(input_model: str, model_provider: str, **kwargs):
    return init_chat_model(model=input_model, model_provider=model_provider, **kwargs)

def inference(input_model: BaseChatModel):
    response = input_model.invoke("What is AI")
    print(response.content)


if __name__ == "__main__":
    model = get_chat_model(
        input_model=str(os.getenv("AZURE_MODEL_NAME")),  # Azure deployment name
        model_provider="openai",  # not "azure_openai"
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    inference(model)
