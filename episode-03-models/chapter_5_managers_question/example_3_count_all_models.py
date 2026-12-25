from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.callbacks import get_usage_metadata_callback

load_dotenv()

brains = {
    "super": init_chat_model("openrouter:nvidia/nemotron-3.5-super-vl:free"),
    "nano": init_chat_model("openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"),
    "ultra": init_chat_model("openrouter:nvidia/nemotron-3-ultra-550b-a55b:free"),
}

with get_usage_metadata_callback() as counter:
    for name, model in brains.items():
        model.invoke("Say hello")

for model_name, usage in counter.usage_metadata.items():
    print(model_name, "->", usage["output_tokens"], "tokens out")
