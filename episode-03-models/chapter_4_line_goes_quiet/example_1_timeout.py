from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

# Step 1, the mistake: 30 milliseconds. It should fail at once.
model = init_chat_model(MODEL, timeout=30)

# Step 2, the fix: 30 seconds. Put a # before the line above, remove this one.
# model = init_chat_model(MODEL, timeout=30_000)

# retries=None: no second try, so we see the mistake at once
print(model.invoke("How do I block my card? One sentence.", retries=None).text)
