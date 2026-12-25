from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

support = init_chat_model(MODEL, temperature=0)
ideas = init_chat_model(MODEL, temperature=1.5)

print("support:", support.invoke("How do I block my card? One sentence.").text)
print("ideas:", ideas.invoke("Suggest one name for a children's savings account. Only the name.").text)
