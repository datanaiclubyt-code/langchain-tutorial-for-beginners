from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

NAMES = {"fast": "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
         "strong": "openrouter:nvidia/nemotron-3.5-super-vl:free"}


def monthly_payment(amount, rate, months):
    r = rate / 12 / 100
    return amount * r * (1 + r) ** months / ((1 + r) ** months - 1)


fast = init_chat_model(NAMES["fast"], temperature=0)
strong = init_chat_model(NAMES["strong"])

questions = [
    "What is a savings account? One sentence.",
    "I may lose my job soon. Should I take a loan now or wait? Give me advice in two sentences.",
    "I need a loan of five lakh rupees. What will I pay every month?",
]

rule = "Answer with one word: EASY, HARD or MATHS. Question: "

for question in questions:
    label = fast.invoke(rule + question).text.upper()

    if "MATHS" in label:
        answer = f"You pay about {monthly_payment(500_000, 10.5, 36):,.0f} rupees a month."
    elif "HARD" in label:
        answer = strong.invoke(question).text
    else:
        answer = fast.invoke(question).text

    print(label, "->", answer)
    print()
