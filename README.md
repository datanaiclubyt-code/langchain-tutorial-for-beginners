# LangChain Tutorial for Beginners

![Python](https://img.shields.io/badge/python-3.11%2B-blue) ![LangChain](https://img.shields.io/badge/langchain-1.6.0-orange) ![Cost](https://img.shields.io/badge/models-free-brightgreen)

The code for the YouTube series by **Data and AI Club**. Small Python files, real models, no paid account needed.

**[Watch the playlist on YouTube](https://youtube.com/playlist?list=PLUxA3ZHtfqAI&si=BzHO6QG8cY2bcEEd)**

## Table of contents

- [Episodes](#episodes)
- [Quick start](#quick-start)
- [What you need](#what-you-need)
- [Packages](#packages)
- [Repository structure](#repository-structure)
- [If something goes wrong](#if-something-goes-wrong)
- [Good to know](#good-to-know)

## Episodes

| Episode | Video | What you learn | Code |
|---|---|---|---|
| [Episode 1](episode-01-introduction/) | [What Is LangChain? Do You Actually Need It, or Just the API?](https://www.youtube.com/watch?v=ZOuAXXTa7W4) | What LangChain is, when to use it, the alternatives | Coming soon |
| [Episode 2](episode-02-messages/) | [LangChain Messages in Depth: Why Your AI Forgets You](https://www.youtube.com/watch?v=pjzKp02YZRM) | Messages, chat memory, tokens, streaming | Coming soon |
| [Episode 3](episode-03-models/) | LangChain Models in Depth: Which AI Should Answer? (video coming soon) | Connect, choose, tune, stream and switch models | **Ready, with PDF** |

Next up: structured output.

## Quick start

**1. Get the code**

```bash
git clone https://github.com/datanaiclubyt-code/langchain-tutorial-for-beginners.git
cd langchain-tutorial-for-beginners
```

No Git? Click **Code > Download ZIP** at the top of this page.

**2. Make a virtual environment**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the packages**

```bash
cd episode-03-models
pip install -r requirements.txt
```

**4. Add your own key**

Make a free key on [openrouter.ai](https://openrouter.ai). Copy `.env.example` to a new file named `.env` and put your key in it:

```
OPENROUTER_API_KEY=your-key-here
```

**5. Run your first example**

```bash
python chapter_1_three_brains/example_1_three_models.py
```

## What you need

- Python 3.11 or newer (the files were tested on 3.13)
- A free OpenRouter account
- Any editor. The videos use VS Code.

## Packages

| Package | Version | What it does here |
|---|---|---|
| [langchain](https://pypi.org/project/langchain/) | 1.6.0 | `init_chat_model` and the message types |
| [langchain-core](https://pypi.org/project/langchain-core/) | 1.9.4 | The base under LangChain, also the token counter |
| [langchain-openrouter](https://pypi.org/project/langchain-openrouter/) | 0.3.0 | Connects LangChain to the models on OpenRouter |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | any | Reads your key from the `.env` file |

Each episode has its own `requirements.txt` with the versions used in the video.

## Repository structure

```
langchain-tutorial-for-beginners/
├── README.md
├── .gitignore
├── episode-01-introduction/      files coming soon
├── episode-02-messages/          files coming soon
└── episode-03-models/
    ├── README.md                 setup and a list of every file
    ├── ep03_all_the_code.pdf     all the code in one PDF
    ├── requirements.txt
    ├── .env.example              copy it to .env
    ├── the_question.py           the question from the start of the video
    ├── max.py                    the full app
    └── chapter_1 ... chapter_9   the examples, in video order
```

## If something goes wrong

| You see | Do this |
|---|---|
| `OPENROUTER_API_KEY must be set` | Check that the file is named `.env` (not `.env.txt`) and sits in the episode folder |
| `ModuleNotFoundError` | Activate the virtual environment and install the packages again |
| Too many requests | Free models have a daily limit. Wait, or use another model |
| Model not found | Free models can be switched off. Put another name from [openrouter.ai/models](https://openrouter.ai/models) in the file |
| PowerShell blocks `Activate.ps1` | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then try again |

## Good to know

- Never upload or share your `.env` file. This repository ignores it, so Git will not pick it up.
- Models answer differently every time. Your output will not match the video word for word.
- The bank, the customers and all numbers in the examples are made up. Nothing here is financial advice.

Questions or a mistake in the code? Open an [issue](https://github.com/datanaiclubyt-code/langchain-tutorial-for-beginners/issues) or write a comment under the video.
