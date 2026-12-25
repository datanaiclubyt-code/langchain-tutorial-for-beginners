<div align="center">

# LangChain Tutorial for Beginners

**Learn LangChain step by step, with small Python files you can run yourself.**

![Python](https://img.shields.io/badge/python-3.11%2B-blue) ![LangChain](https://img.shields.io/badge/langchain-1.6.0-orange) ![Models](https://img.shields.io/badge/models-free-brightgreen)

[**▶ Watch the playlist**](https://youtube.com/playlist?list=PLUxA3ZHtfqAI&si=BzHO6QG8cY2bcEEd) &nbsp;•&nbsp; [**🚀 Quick start**](#-quick-start) &nbsp;•&nbsp; [**💻 Newest code**](episode-03-models/) &nbsp;•&nbsp; [**❓ Help**](#-something-not-working)

</div>

## 📺 Episodes

| Video | What you learn | Code |
|:---:|---|:---:|
| <a href="https://www.youtube.com/watch?v=ZOuAXXTa7W4"><img src="assets/episode-01.jpg" width="250" alt="Episode 1"></a><br>**Episode 1** | **[What Is LangChain?](https://www.youtube.com/watch?v=ZOuAXXTa7W4)**<br>Do you actually need it, or just the API? | [Topics](episode-01-introduction/)<br>⏳ code soon |
| <a href="https://www.youtube.com/watch?v=pjzKp02YZRM"><img src="assets/episode-02.jpg" width="250" alt="Episode 2"></a><br>**Episode 2** | **[LangChain Messages in Depth](https://www.youtube.com/watch?v=pjzKp02YZRM)**<br>Why your AI forgets you, and how to give it a memory | [Topics](episode-02-messages/)<br>⏳ code soon |
| <a href="https://www.youtube.com/watch?v=Idfi3jtZEX8"><img src="assets/episode-03.jpg" width="250" alt="Episode 3"></a><br>**Episode 3** | **[LangChain Models in Depth](https://www.youtube.com/watch?v=Idfi3jtZEX8)**<br>Which AI should answer? Connect, choose, tune, stream and switch models | **[✅ Open the code](episode-03-models/)**<br>[PDF](episode-03-models/ep03_all_the_code.pdf) |

**Next episode:** structured output.

## 🚀 Quick start

> [!TIP]
> New to Git? Click the green **Code** button at the top, then **Download ZIP**, and continue with step 2.

**1. Get the code**

```bash
git clone https://github.com/datanaiclubyt-code/langchain-tutorial-for-beginners.git
cd langchain-tutorial-for-beginners
```

**2. Make a virtual environment** (open your system)

<details>
<summary><b>Windows</b></summary>
<br>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary><b>macOS and Linux</b></summary>
<br>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

**3. Install the packages**

```bash
cd episode-03-models
pip install -r requirements.txt
```

**4. Add your free key**

Make a key on [openrouter.ai](https://openrouter.ai). Copy `.env.example`, name the copy `.env`, and put your key in it:

```
OPENROUTER_API_KEY=your-key-here
```

> [!CAUTION]
> Never share your `.env` file and never show it on a screen. Git ignores it in this repository.

**5. Run your first example** 🎉

```bash
python chapter_1_three_brains/example_1_three_models.py
```

Three AI models answer the same question. From here, open [Episode 3](episode-03-models/) and follow the video.

## ❓ Something not working?

Click the message you see:

<details>
<summary><b>OPENROUTER_API_KEY must be set</b></summary>
<br>

Check that the file is named `.env` (not `.env.txt`) and sits in the episode folder.

</details>

<details>
<summary><b>ModuleNotFoundError</b></summary>
<br>

Activate the virtual environment (step 2) and install the packages again (step 3).

</details>

<details>
<summary><b>Too many requests</b></summary>
<br>

Free models have a daily limit. Wait, or use another model.

</details>

<details>
<summary><b>The model was not found</b></summary>
<br>

Free models can be switched off. Pick another name on [openrouter.ai/models](https://openrouter.ai/models) and put it in the file.

</details>

<details>
<summary><b>PowerShell does not let me run Activate.ps1</b></summary>
<br>

Run this, then try again. It only counts for the window you have open:

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

</details>

Still stuck? [Open an issue](https://github.com/datanaiclubyt-code/langchain-tutorial-for-beginners/issues) or write a comment under the video.

## 📦 More details

<details>
<summary><b>Packages and versions</b></summary>
<br>

| Package | Version | What it does here |
|---|---|---|
| [langchain](https://pypi.org/project/langchain/) | 1.6.0 | `init_chat_model` and the message types |
| [langchain-core](https://pypi.org/project/langchain-core/) | 1.9.4 | The base under LangChain, also the token counter |
| [langchain-openrouter](https://pypi.org/project/langchain-openrouter/) | 0.3.0 | Connects LangChain to the models on OpenRouter |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | any | Reads your key from the `.env` file |

You need Python 3.11 or newer.

</details>

<details>
<summary><b>Folder structure</b></summary>
<br>

```
langchain-tutorial-for-beginners/
├── episode-01-introduction/      topics (code soon)
├── episode-02-messages/          topics (code soon)
└── episode-03-models/
    ├── README.md                 start here
    ├── ep03_all_the_code.pdf     all the code in one PDF
    ├── requirements.txt          the packages
    ├── .env.example              copy it to .env
    ├── the_question.py           the start of the video
    ├── max.py                    the full app
    └── chapter_1 ... chapter_9   the examples, in video order
```

</details>

> [!NOTE]
> Models answer differently every time, so your output will not match the video word for word. The bank, the customers and all numbers are made up. Nothing here is financial advice.

<div align="center">

**Was this useful?** Give the repository a ⭐ and [watch the series](https://youtube.com/playlist?list=PLUxA3ZHtfqAI&si=BzHO6QG8cY2bcEEd).

Made by **Data and AI Club**

</div>
