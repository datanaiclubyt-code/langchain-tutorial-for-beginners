import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# load_dotenv()                                # the key is taken away
os.environ.pop("OPENROUTER_API_KEY", None)     # also if Windows knows the key

model = init_chat_model("openrouter:nvidia/nemotron-3.5-super-vl:free")

print("We never get here.")
print(model.invoke("What is a savings account?").text)
