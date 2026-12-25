# Episode 3: LangChain Models in Depth

**Which AI should answer?** One day at a bank with Max, a small AI assistant in Python. You connect several models, choose the right one, tune it, stream it and switch it while the app is running.

[Back to all episodes](../README.md) | [Watch the playlist](https://youtube.com/playlist?list=PLUxA3ZHtfqAI&si=BzHO6QG8cY2bcEEd) | [All the code as a PDF](ep03_all_the_code.pdf)

## Table of contents

- [Setup](#setup)
- [Summary](#summary)
- [All files](#all-files)
- [The full app](#run-the-full-app)
- [Your turn](#your-turn)
- [Good to know](#good-to-know)

## Setup

You need Python 3.11 or newer. Making a virtual environment is explained in the [quick start](../README.md#quick-start).

```bash
cd episode-03-models
pip install -r requirements.txt
```

Copy `.env.example`, name the copy `.env`, and put your own free key from [openrouter.ai](https://openrouter.ai) in it:

```
OPENROUTER_API_KEY=your-key-here
```

Run the files from this folder:

```bash
python chapter_1_three_brains/example_1_three_models.py
```

Two files need no key: `chapter_5_managers_question/example_2_tokens_to_money.py` and `chapter_9_case_solved/example_1_monthly_payment.py`.

## Summary

The folders `chapter_1` to `chapter_9` are the parts of this one video, named as you see them on the screen.

| Time | Part | You learn | Files |
|---|---|---|---|
| 0:48 | [The question](#the-question) | three models, three numbers | 1 |
| 4:41 | [1 · Three brains](#1--three-brains) | `init_chat_model`, API keys | 2 |
| 7:22 | [2 · Read the label](#2--read-the-label) | `model.profile`, context window | 2 |
| 11:11 | [3 · Two answers](#3--two-answers) | `temperature`, `top_p`, `top_k` | 5 |
| 15:58 | [4 · The line goes quiet](#4--the-line-goes-quiet) | `timeout`, `max_retries`, `with_fallbacks` | 4 |
| 19:56 | [5 · The manager's question](#5--the-managers-question) | `usage_metadata`, cost | 3 |
| 23:11 | [6 · The silent screen](#6--the-silent-screen) | `invoke`, `stream` | 2 |
| 25:02 | [7 · The queue](#7--the-queue) | `batch`, `max_concurrency`, async | 5 |
| 28:19 | [8 · The brain swap](#8--the-brain-swap) | `configurable_fields` | 4 |
| 31:55 | [9 · Case solved](#9--case-solved) | routing: easy, hard or maths | 2 |
| 33:57 | [The full app: Max](#the-full-app-max) | everything together | 1 |

**Eight things to remember**

1. The model in your code is only a remote control. Hold several and pick which button to press.
2. Every model has limits. Read the profile before you send a big file.
3. Temperature 0 means steady, not correct.
4. Every model fails one day. Always have a plan B.
5. Every answer has a price, also the part you do not see.
6. A person is waiting: `stream`. A program is waiting: `invoke`.
7. Do not wait five times if you can wait once: `batch`.
8. The model is a setting. The app stays.

And the ending: for an exact number, use plain code, not a model.

## All files

The time shows where each file appears in the video.

### The question

| Time | File | What it shows |
|---|---|---|
| 0:48 | [the_question.py](the_question.py) | One loan question, three models, three different numbers. |

### 1 · Three brains

| Time | File | What it shows |
|---|---|---|
| 4:41 | [example_1_three_models.py](chapter_1_three_brains/example_1_three_models.py) | Three models in one dictionary, one loop asks them all. |
| 5:54 | [example_2_missing_key.py](chapter_1_three_brains/example_2_missing_key.py) | What happens without a key. This file should fail. |

### 2 · Read the label

| Time | File | What it shows |
|---|---|---|
| 7:22 | [example_1_print_profiles.py](chapter_2_read_the_label/example_1_print_profiles.py) | model.profile: how much can it read, images, structured output. No request is sent. |
| 8:10 | [example_2_who_can_read_it.py](chapter_2_read_the_label/example_2_who_can_read_it.py) | Which model can read a file of 300,000 tokens? |

### 3 · Two answers

| Time | File | What it shows |
|---|---|---|
| 11:11 | [example_1_calm_and_wild.py](chapter_3_two_answers/example_1_calm_and_wild.py) | Temperature 0 and 1.5, three times each. |
| 13:34 | [example_2_for_one_call.py](chapter_3_two_answers/example_2_for_one_call.py) | A setting inside invoke counts for that one call only. |
| 13:56 | [example_3_top_p.py](chapter_3_two_answers/example_3_top_p.py) | top_p: a shorter word list. |
| 14:32 | [example_4_top_k_warning.py](chapter_3_two_answers/example_4_top_k_warning.py) | top_k is not a standard setting here, so LangChain warns. |
| 15:09 | [example_5_support_and_ideas.py](chapter_3_two_answers/example_5_support_and_ideas.py) | Same model, two characters: calm for support, wild for ideas. |

### 4 · The line goes quiet

| Time | File | What it shows |
|---|---|---|
| 15:58 | [example_1_timeout.py](chapter_4_line_goes_quiet/example_1_timeout.py) | timeout in this package means milliseconds. First the mistake, then the fix. |
| 16:33 | [example_2_try_again.py](chapter_4_line_goes_quiet/example_2_try_again.py) | max_retries. In this package version, 2 means: keep trying for about five minutes. |
| 18:20 | [example_3_polite_error.py](chapter_4_line_goes_quiet/example_3_polite_error.py) | The real error goes to the log, the customer gets a kind sentence. |
| 18:58 | [example_4_plan_b.py](chapter_4_line_goes_quiet/example_4_plan_b.py) | with_fallbacks: the backup answers. The main model really was switched off. |

### 5 · The manager's question

| Time | File | What it shows |
|---|---|---|
| 19:56 | [example_1_say_hello.py](chapter_5_managers_question/example_1_say_hello.py) | usage_metadata: 33 tokens for one word. |
| 21:05 | [example_2_tokens_to_money.py](chapter_5_managers_question/example_2_tokens_to_money.py) | Tokens to money, with example prices. Runs without a key. |
| 21:35 | [example_3_count_all_models.py](chapter_5_managers_question/example_3_count_all_models.py) | One counter for several models. |

### 6 · The silent screen

| Time | File | What it shows |
|---|---|---|
| 23:11 | [example_1_invoke_or_stream.py](chapter_6_silent_screen/example_1_invoke_or_stream.py) | Same question, same clock: invoke against stream. |
| 24:12 | [example_2_add_the_pieces.py](chapter_6_silent_screen/example_2_add_the_pieces.py) | chunk + chunk = the whole message, with its token count. |

### 7 · The queue

| Time | File | What it shows |
|---|---|---|
| 25:02 | [example_1_loop_or_batch.py](chapter_7_the_queue/example_1_loop_or_batch.py) | Five questions one by one, then all together. |
| 26:26 | [example_2_two_counters.py](chapter_7_the_queue/example_2_two_counters.py) | max_concurrency: only two calls at the same time. |
| 26:33 | [example_3_one_fails.py](chapter_7_the_queue/example_3_one_fails.py) | return_exceptions: one question fails, the others are safe. |
| 26:57 | [example_4_first_ready_first_out.py](chapter_7_the_queue/example_4_first_ready_first_out.py) | batch_as_completed: whoever is ready goes first. |
| 27:07 | [example_5_async.py](chapter_7_the_queue/example_5_async.py) | ainvoke: the program can do other things while it waits. |

### 8 · The brain swap

| Time | File | What it shows |
|---|---|---|
| 28:19 | [example_1_two_brains_one_object.py](chapter_8_brain_swap/example_1_two_brains_one_object.py) | configurable_fields: change the model for one call. |
| 28:49 | [example_2_loud_trap.py](chapter_8_brain_swap/example_2_loud_trap.py) | Without "openrouter:" in front of the name. This file should fail. |
| 29:11 | [example_3_quiet_trap.py](chapter_8_brain_swap/example_3_quiet_trap.py) | max_tokens is not in the list, so it is ignored without a warning. |
| 29:51 | [example_4_swap_in_a_chat.py](chapter_8_brain_swap/example_4_swap_in_a_chat.py) | A small chat: /brain strong swaps the model, the messages stay. |

### 9 · Case solved

| Time | File | What it shows |
|---|---|---|
| 31:55 | [example_1_monthly_payment.py](chapter_9_case_solved/example_1_monthly_payment.py) | The formula: no model, no token, the same answer every time. Runs without a key. |
| 32:20 | [example_2_who_should_answer.py](chapter_9_case_solved/example_2_who_should_answer.py) | A sorter: easy, hard or maths. Then a plain if. |

### The full app: Max

| Time | File | What it shows |
|---|---|---|
| 33:57 | [max.py](max.py) | Everything from the day in one small chat. Type exit to stop, /brain fast or /brain strong to choose the model, /brain auto to let Max choose. |

## Run the full app

```bash
python max.py
```

| Type | What happens |
|---|---|
| any question | Max sorts it (easy, hard or maths) and picks who answers |
| `/brain fast` or `/brain strong` | You choose the model |
| `/brain auto` | Max chooses again |
| `exit` | Stop, and see how many tokens the answers used |

For maths questions Max always uses the loan from the video (5,00,000 rupees, 10.5 %, 36 months). Reading the numbers from the sentence is the topic of the next video.

## Your turn

1. Add a fourth model to the dictionary.
2. Break your main model and watch the backup answer.
3. Let Max print the tokens of every single answer, not only the total.

## Good to know

- `example_2_missing_key.py` and `example_2_loud_trap.py` fail on purpose. `example_1_timeout.py` fails until you use the fix inside it.
- In `langchain-openrouter` 0.3.0, `timeout` is in milliseconds. Other packages often use seconds.
- Free models have a daily limit and can be switched off. If one is gone, use another model name.
- The bank, the customers and all numbers are made up. This is not financial advice.
