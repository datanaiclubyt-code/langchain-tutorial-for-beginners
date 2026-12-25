from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

model = init_chat_model(MODEL)
question = "Explain how a home loan works. Two sentences."
messages = [HumanMessage(question)]

full = None

for chunk in model.stream(question):
    print(chunk.text, end="", flush=True)
    full = chunk if full is None else full + chunk

print()
print(full.usage_metadata)
messages.append(full)
print(len(messages), "messages in the list")
