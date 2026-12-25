import asyncio
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MODEL = "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

model = init_chat_model(MODEL)


async def main():
    answer = await model.ainvoke("What is a savings account?")
    print(answer.text)


asyncio.run(main())
