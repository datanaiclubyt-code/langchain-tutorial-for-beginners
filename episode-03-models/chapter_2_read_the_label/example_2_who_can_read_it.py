from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

brains = {
    "super": init_chat_model("openrouter:nvidia/nemotron-3.5-super-vl:free"),
    "nano": init_chat_model("openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"),
    "ultra": init_chat_model("openrouter:nvidia/nemotron-3-ultra-550b-a55b:free"),
}

FILE_TOKENS = 300_000

for name, model in brains.items():
    if model.profile["max_input_tokens"] > FILE_TOKENS:
        print(name, "can read the file")
