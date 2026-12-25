from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

model = init_chat_model(MODEL)

questions = [
    "How do I block a lost card? One sentence.",
    "What is a home loan? One sentence.",
    "How do I change my address? One sentence.",
    "What are normal bank opening hours? One sentence.",
    "What is a savings account? One sentence.",
]

for i, answer in model.batch_as_completed(questions):
    print(questions[i], "->", answer.text[:60])
