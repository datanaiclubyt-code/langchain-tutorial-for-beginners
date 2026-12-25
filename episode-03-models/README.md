<div align="center">

# Episode 3: LangChain Models in Depth

<a href="https://www.youtube.com/watch?v=Idfi3jtZEX8"><img src="../assets/episode-03.jpg" width="480" alt="Episode 3"></a>

**Three AIs, three different answers. Which one should you trust?**

[**▶ Watch the video**](https://www.youtube.com/watch?v=Idfi3jtZEX8) &nbsp;•&nbsp; [**📄 Code as PDF**](ep03_all_the_code.pdf) &nbsp;•&nbsp; [**🤖 The full app**](#-the-full-app) &nbsp;•&nbsp; [All episodes](../README.md)

</div>

Spend one day at a bank with **Max**, a small AI assistant in Python. By the evening you can connect several models, choose the right one, tune it, stream it and switch it while the app is running.

## 🚀 Set up in 3 steps

```bash
cd episode-03-models
pip install -r requirements.txt
```

1. Run the two lines above. (First time with Python? Use the [full quick start](../README.md#-quick-start).)
2. Copy `.env.example`, name the copy `.env`, and add your free key from [openrouter.ai](https://openrouter.ai).
3. Run the first example:

```bash
python chapter_1_three_brains/example_1_three_models.py
```

> [!TIP]
> No key yet? These two files run without one: [tokens to money](chapter_5_managers_question/example_2_tokens_to_money.py) and [monthly payment](chapter_9_case_solved/example_1_monthly_payment.py).

## 📂 The code, in video order

Click a part to see its files. The time shows where it starts in the video.

<details>
<summary><b>The question</b> &nbsp;·&nbsp; one question, three models &nbsp;·&nbsp; 0:48<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [0:48](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=48s) | [the_question.py](the_question.py) | One loan question, three models, three different numbers. |

</details>

<details open>
<summary><b>1 · Three brains</b> &nbsp;·&nbsp; connect models, API keys &nbsp;·&nbsp; 4:41<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [4:41](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=281s) | [example_1_three_models.py](chapter_1_three_brains/example_1_three_models.py) | Three models in one dictionary, one loop asks them all. |
| [5:54](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=354s) | [example_2_missing_key.py](chapter_1_three_brains/example_2_missing_key.py) | What happens without a key. This file should fail. |

</details>

<details>
<summary><b>2 · Read the label</b> &nbsp;·&nbsp; model profiles, context window &nbsp;·&nbsp; 7:22<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [7:22](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=442s) | [example_1_print_profiles.py](chapter_2_read_the_label/example_1_print_profiles.py) | model.profile: how much can it read, images, structured output. No request is sent. |
| [8:10](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=490s) | [example_2_who_can_read_it.py](chapter_2_read_the_label/example_2_who_can_read_it.py) | Which model can read a file of 300,000 tokens? |

</details>

<details>
<summary><b>3 · Two answers</b> &nbsp;·&nbsp; temperature, top_p, top_k &nbsp;·&nbsp; 11:11<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [11:11](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=671s) | [example_1_calm_and_wild.py](chapter_3_two_answers/example_1_calm_and_wild.py) | Temperature 0 and 1.5, three times each. |
| [13:34](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=814s) | [example_2_for_one_call.py](chapter_3_two_answers/example_2_for_one_call.py) | A setting inside invoke counts for that one call only. |
| [13:56](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=836s) | [example_3_top_p.py](chapter_3_two_answers/example_3_top_p.py) | top_p: a shorter word list. |
| [14:32](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=872s) | [example_4_top_k_warning.py](chapter_3_two_answers/example_4_top_k_warning.py) | top_k is not a standard setting here, so LangChain warns. |
| [15:09](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=909s) | [example_5_support_and_ideas.py](chapter_3_two_answers/example_5_support_and_ideas.py) | Same model, two characters: calm for support, wild for ideas. |

</details>

<details>
<summary><b>4 · The line goes quiet</b> &nbsp;·&nbsp; timeout, retries, backup model &nbsp;·&nbsp; 15:58<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [15:58](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=958s) | [example_1_timeout.py](chapter_4_line_goes_quiet/example_1_timeout.py) | timeout in this package means milliseconds. First the mistake, then the fix. |
| [16:33](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=993s) | [example_2_try_again.py](chapter_4_line_goes_quiet/example_2_try_again.py) | max_retries. In this package version, 2 means: keep trying for about five minutes. |
| [18:20](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1100s) | [example_3_polite_error.py](chapter_4_line_goes_quiet/example_3_polite_error.py) | The real error goes to the log, the customer gets a kind sentence. |
| [18:58](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1138s) | [example_4_plan_b.py](chapter_4_line_goes_quiet/example_4_plan_b.py) | with_fallbacks: the backup answers. The main model really was switched off. |

</details>

<details>
<summary><b>5 · The manager's question</b> &nbsp;·&nbsp; tokens and cost &nbsp;·&nbsp; 19:56<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [19:56](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1196s) | [example_1_say_hello.py](chapter_5_managers_question/example_1_say_hello.py) | usage_metadata: 33 tokens for one word. |
| [21:05](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1265s) | [example_2_tokens_to_money.py](chapter_5_managers_question/example_2_tokens_to_money.py) | Tokens to money, with example prices. Runs without a key. |
| [21:35](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1295s) | [example_3_count_all_models.py](chapter_5_managers_question/example_3_count_all_models.py) | One counter for several models. |

</details>

<details>
<summary><b>6 · The silent screen</b> &nbsp;·&nbsp; streaming &nbsp;·&nbsp; 23:11<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [23:11](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1391s) | [example_1_invoke_or_stream.py](chapter_6_silent_screen/example_1_invoke_or_stream.py) | Same question, same clock: invoke against stream. |
| [24:12](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1452s) | [example_2_add_the_pieces.py](chapter_6_silent_screen/example_2_add_the_pieces.py) | chunk + chunk = the whole message, with its token count. |

</details>

<details>
<summary><b>7 · The queue</b> &nbsp;·&nbsp; batch and async &nbsp;·&nbsp; 25:02<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [25:02](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1502s) | [example_1_loop_or_batch.py](chapter_7_the_queue/example_1_loop_or_batch.py) | Five questions one by one, then all together. |
| [26:26](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1586s) | [example_2_two_counters.py](chapter_7_the_queue/example_2_two_counters.py) | max_concurrency: only two calls at the same time. |
| [26:33](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1593s) | [example_3_one_fails.py](chapter_7_the_queue/example_3_one_fails.py) | return_exceptions: one question fails, the others are safe. |
| [26:57](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1617s) | [example_4_first_ready_first_out.py](chapter_7_the_queue/example_4_first_ready_first_out.py) | batch_as_completed: whoever is ready goes first. |
| [27:07](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1627s) | [example_5_async.py](chapter_7_the_queue/example_5_async.py) | ainvoke: the program can do other things while it waits. |

</details>

<details>
<summary><b>8 · The brain swap</b> &nbsp;·&nbsp; switch models at runtime &nbsp;·&nbsp; 28:19<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [28:19](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1699s) | [example_1_two_brains_one_object.py](chapter_8_brain_swap/example_1_two_brains_one_object.py) | configurable_fields: change the model for one call. |
| [28:49](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1729s) | [example_2_loud_trap.py](chapter_8_brain_swap/example_2_loud_trap.py) | Without "openrouter:" in front of the name. This file should fail. |
| [29:11](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1751s) | [example_3_quiet_trap.py](chapter_8_brain_swap/example_3_quiet_trap.py) | max_tokens is not in the list, so it is ignored without a warning. |
| [29:51](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1791s) | [example_4_swap_in_a_chat.py](chapter_8_brain_swap/example_4_swap_in_a_chat.py) | A small chat: /brain strong swaps the model, the messages stay. |

</details>

<details>
<summary><b>9 · Case solved</b> &nbsp;·&nbsp; who should answer? &nbsp;·&nbsp; 31:55<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [31:55](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1915s) | [example_1_monthly_payment.py](chapter_9_case_solved/example_1_monthly_payment.py) | The formula: no model, no token, the same answer every time. Runs without a key. |
| [32:20](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=1940s) | [example_2_who_should_answer.py](chapter_9_case_solved/example_2_who_should_answer.py) | A sorter: easy, hard or maths. Then a plain if. |

</details>

<details>
<summary><b>The full app: Max</b> &nbsp;·&nbsp; everything together &nbsp;·&nbsp; 33:57<b></b></summary>
<br>

| Video | File | What it shows |
|:---:|---|---|
| [33:57](https://www.youtube.com/watch?v=Idfi3jtZEX8&t=2037s) | [max.py](max.py) | Everything from the day in one small chat. Type exit to stop, /brain fast or /brain strong to choose the model, /brain auto to let Max choose. |

</details>


> [!IMPORTANT]
> Two files fail on purpose, to show you the error: `example_2_missing_key.py` and `example_2_loud_trap.py`. `example_1_timeout.py` fails until you use the fix inside it.

## 🤖 The full app

[max.py](max.py) puts everything together. This is how Max decides who answers:

```mermaid
flowchart LR
    Q([Your question]) --> S{Easy, hard<br>or maths?}
    S -->|easy| F[Fast model]
    S -->|hard| B[Strong model]
    S -->|maths| P[Plain Python]
    F --> A([Answer])
    B --> A
    P --> A
    F -.->|error| K[Backup model]
    B -.->|error| K
    K --> A
```

```bash
python max.py
```

| Type this | What happens |
|---|---|
| any question | Max sorts it and picks who answers |
| `/brain fast` or `/brain strong` | You choose the model |
| `/brain auto` | Max chooses again |
| `exit` | Stop, and see how many tokens the answers used |

For maths questions Max always uses the loan from the video (5,00,000 rupees, 10.5 %, 36 months). Reading the numbers from your sentence comes in the next episode.

## 📝 More from the video

<details>
<summary><b>Three exercises to practise</b></summary>
<br>

1. Add a fourth model to the dictionary.
2. Break your main model and watch the backup answer.
3. Let Max print, at the end of the chat, how many tokens were used by each answer.

</details>

<details>
<summary><b>Cheat sheet: eight things to remember</b></summary>
<br>

1. The model in your code is only a remote control. You can hold several.
2. Every model has limits. Read the profile before you send a big file.
3. Temperature 0 means steady, not correct.
4. Every model fails one day. Always have a plan B.
5. Every answer has a price, also the part you do not see.
6. A person is waiting: `stream`. A program is waiting: `invoke`.
7. Do not wait five times if you can wait once: `batch`.
8. The model is a setting. The app stays.

</details>

<details>
<summary><b>Good to know</b></summary>
<br>

- The folders `chapter_1` to `chapter_9` are the parts of this one video, named as you see them on the screen.
- Free models have a daily limit and can be switched off. If one is gone, use another model name.
- The bank, the customers and all numbers are made up. This is not financial advice.

</details>

<div align="center">

[⬆ Back to top](#episode-3-langchain-models-in-depth) &nbsp;•&nbsp; [All episodes](../README.md) &nbsp;•&nbsp; [Watch the playlist](https://youtube.com/playlist?list=PLUxA3ZHtfqAI&si=BzHO6QG8cY2bcEEd)

</div>
