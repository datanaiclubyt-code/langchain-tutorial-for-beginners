import time
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

model = init_chat_model(MODEL)
question = "Explain how a home loan works."

start = time.time()
answer = model.invoke(question)
print("invoke, first word after", round(time.time() - start, 1), "seconds")

start = time.time()
first = None

for chunk in model.stream(question):
    if chunk.text and first is None:
        first = time.time() - start
    print(chunk.text, end="", flush=True)

print("\nstream, first word after", round(first, 1), "seconds")
print("stream, finished after", round(time.time() - start, 1), "seconds")
