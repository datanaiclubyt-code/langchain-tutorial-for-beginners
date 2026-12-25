from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

max_model = init_chat_model(
    "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    configurable_fields=("model", "temperature"),
)

question = "Which brain is best for a hard question? One sentence."

max_model.invoke(question, config={"configurable": {
    "model": "nvidia/nemotron-3.5-super-vl:free"}})
