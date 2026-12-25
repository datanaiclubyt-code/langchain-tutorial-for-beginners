from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()

max_model = init_chat_model(
    "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    configurable_fields=("model", "temperature"),
)

messages = [SystemMessage("You are Max, a bank assistant. Be polite and short. Never ask for a PIN.")]

NAMES = {"fast": "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
         "strong": "openrouter:nvidia/nemotron-3.5-super-vl:free"}
current = NAMES["fast"]

chat = [
    "Hi, I'm Alex.",
    "/brain strong",
    "Loan A: 10%, five years, a fee, no early payback. "
    "Loan B: 11%, three years, no fee, early payback allowed. "
    "I may get a bonus next year. Which one fits me better, and why?",
    "What is my name?",
]

for text in chat:
    print("You:", text)
    if text.startswith("/brain "):
        current = NAMES[text.split()[1]]
        continue
    messages.append(HumanMessage(text))
    reply = max_model.invoke(messages, config={"configurable": {"model": current}})
    messages.append(reply)
    print("Max:", reply.text)
