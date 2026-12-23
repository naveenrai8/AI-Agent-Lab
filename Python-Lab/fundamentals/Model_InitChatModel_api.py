from langchain.chat_models import init_chat_model, BaseChatModel
from common.logger_wrapper import configure_logfire
import os

logfire = configure_logfire()


def get_chat_model(model: str, model_provider: str, **kwargs):
    return init_chat_model(model=model, model_provider=model_provider, **kwargs)

def inference(model: BaseChatModel):
    response = model.invoke("What is AI")
    print(response.content)


if __name__ == "__main__":
    # get_chat_model(model="qwen/qwen3.6-27b", model_provider="groq")
    model = get_chat_model(
        model="gpt-5.4-nano",  # Azure deployment name
        model_provider="openai",  # not "azure_openai"
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"],  # .../openai/v1
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    inference(model)
