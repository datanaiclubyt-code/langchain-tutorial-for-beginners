from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()

NAMES = {"fast": "openrouter:nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
         "strong": "openrouter:nvidia/nemotron-3.5-super-vl:free"}


def monthly_payment(amount, rate, months):
    r = rate / 12 / 100
    return amount * r * (1 + r) ** months / ((1 + r) ** months - 1)


# 10:30 calm for sorting questions · 12:00 a timeout for every model and a plan B
sorter = init_chat_model(NAMES["fast"], temperature=0, timeout=30_000, max_retries=1)
backup = init_chat_model(NAMES["strong"], timeout=60_000, max_retries=1)

# 4:45 the brain is a setting
max_model = init_chat_model(
    NAMES["fast"],
    configurable_fields=("model", "temperature"),
    timeout=60_000,
    max_retries=1,
)

messages = [SystemMessage("You are Max, a bank assistant. Be polite and short. Never ask for a PIN.")]
choice = "auto"
tokens = 0


def sort_question(text):
    """5:55 easy, hard or maths?"""
    rule = "Answer with one word: EASY, HARD or MATHS. Question: "
    return sorter.invoke(rule + text).text.upper()


def answer(model, config=None):
    """2:30 show the answer while it is being written, and keep the whole message."""
    full = None
    for chunk in model.stream(messages, config=config):
        print(chunk.text, end="", flush=True)
        full = chunk if full is None else full + chunk
    print()
    return full


while (text := input("You: ")) != "exit":
    if text.startswith("/brain "):
        choice = text.split()[1]
        print("Brain:", choice)
        continue

    messages.append(HumanMessage(text))
    print("Max: ", end="")
    try:
        label = sort_question(text) if choice == "auto" else ""
        if "MATHS" in label:
            # the numbers are typed by hand: reading them from the sentence is the next episode
            print(f"For 5,00,000 rupees, 10.5%, 36 months: {monthly_payment(500_000, 10.5, 36):,.0f} rupees a month.")
            messages.pop()
            continue
        brain = choice if choice in NAMES else ("strong" if "HARD" in label else "fast")
        reply = answer(max_model, {"configurable": {"model": NAMES[brain]}})
    except Exception as error:
        print("\nLOG:", type(error).__name__)
        try:
            reply = answer(backup)
        except Exception as second_error:
            print("\nLOG:", type(second_error).__name__)
            print("Sorry, I can't answer right now. Please try again in a minute.")
            messages.pop()
            continue

    messages.append(reply)
    if reply.usage_metadata:    # 1:30 every answer has a price
        tokens += reply.usage_metadata["total_tokens"]

print("Tokens used by the answers:", tokens)
