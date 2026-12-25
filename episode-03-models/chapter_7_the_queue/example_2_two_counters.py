import time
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

start = time.time()
answers = model.batch(questions, config={"max_concurrency": 2})
print("batch, two at a time:", round(time.time() - start, 1), "seconds")
