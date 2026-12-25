from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

model = init_chat_model(MODEL)

questions = ["What is a home loan? One sentence.", 12345, "What is a savings account? One sentence."]

answers = model.batch(questions, return_exceptions=True)

for question, answer in zip(questions, answers):
    if isinstance(answer, Exception):
        print(question, "-> FAILED:", type(answer).__name__)
    else:
        print(question, "->", answer.text)
