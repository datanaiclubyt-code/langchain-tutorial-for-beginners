from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:cohere/north-mini-code:free"  # this model was switched off

model = init_chat_model(MODEL, timeout=30_000)
question = "How do I block my card? One sentence."

try:
    print(model.invoke(question).text)
except Exception as error:
    print("LOG:", type(error).__name__)
    print("Max: Sorry, I can't answer right now. Please try again in a minute.")
