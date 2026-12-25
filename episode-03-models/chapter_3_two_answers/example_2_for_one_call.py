from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"
question = "Suggest one name for a children's savings account. Only the name."

model = init_chat_model(MODEL, temperature=0)

print("call 1:", model.invoke(question).text)
print("call 2:", model.invoke(question, temperature=1.5).text)
print("call 3:", model.invoke(question).text)
