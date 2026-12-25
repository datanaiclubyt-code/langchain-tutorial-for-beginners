from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

calm = init_chat_model(MODEL, temperature=0)
wild = init_chat_model(MODEL, temperature=1.5)

question = "Suggest one name for a children's savings account. Only the name."

for i in range(3):
    print("calm:", calm.invoke(question).text)

for i in range(3):
    print("wild:", wild.invoke(question).text)
