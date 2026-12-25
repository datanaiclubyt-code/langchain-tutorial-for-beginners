from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

max_model = init_chat_model(
    "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    configurable_fields=("model", "temperature"),
)

question = "Which brain is best for a hard question? One sentence."

a = max_model.invoke(question)
b = max_model.invoke(question, config={"configurable": {
    "model": "openrouter:nvidia/nemotron-3.5-super-vl:free"}})

print(a.response_metadata["model_name"])
print(b.response_metadata["model_name"])
