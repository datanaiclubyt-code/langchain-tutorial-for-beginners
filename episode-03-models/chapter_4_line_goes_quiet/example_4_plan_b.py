from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

question = "How do I block my card? One sentence."

main = init_chat_model("openrouter:cohere/north-mini-code:free", timeout=30_000)
backup = init_chat_model("openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free", timeout=30_000)

max_model = main.with_fallbacks([backup])

answer = max_model.invoke(question)
print(answer.text)
print(answer.response_metadata["model_name"])
