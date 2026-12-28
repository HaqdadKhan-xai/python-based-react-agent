# 🧠 Pure Python ReAct Agent

[Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
[Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge)
[Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
[ReAct](https://img.shields.io/badge/Pattern-ReAct-blueviolet?style=for-the-badge)
[No Framework](https://img.shields.io/badge/Agent%20Framework-None-success?style=for-the-badge)

> A pure Python ReAct agent built without any agent framework, using a **Thought → Action → Observation → Reflection** loop with calculator and Pakistan weather tools, powered by a local Ollama LLM.

---

## 👥 Team

| Member | GitHub |
| --- | --- |
| Member 1 | [@HaqdadKhan-xai](https://github.com/HaqdadKhan-xai) |
| Member 2 | [@enamulhaq768-star](https://github.com/enamulhaq768-star) |
| Member 3 | [@hassan84-coder](https://github.com/hassan84-coder) |

---

## 📌 Overview

This project is a **custom ReAct (Reasoning + Acting) agent** written in pure Python. No LangChain or any other agent framework is used. The complete loop is hand-built:

**Thought** (the LLM decides which tool to use) → **Action** (the tool is called) → **Observation** (the tool result or error is received) → **Reflection** (if there is an error, the input is corrected and the tool is tried again).

The loop always stops at a maximum of **5 steps**, so the agent can never run forever.

<details>
<summary>🤔 Why no framework?</summary>

Building the loop by hand shows how an agent actually works from the inside: how the model output is parsed, how a tool is selected, how errors are handled, and how the agent recovers instead of crashing. A framework would hide all of this behind ready-made classes.

</details>

---

## 🔄 Workflow

[ReAct Workflow](workflow.png)

The user sends a query. The LLM thinks and selects a tool, the tool performs an action in the environment, and the observation comes back. If the observation is an error, **Reflection** fixes the input and the loop repeats, up to a maximum of 5 steps. When the tool succeeds, the final answer is returned to the user.

<details>
<summary>👀 See an example trace (click to expand)</summary>

```text
USER INPUT: fort monrou

[Step 1/5]
Thought: It is a weather question, so the weather tool should be used.
Action: weather("Fort Monrou")
Observation: Error - City 'Fort Monrou' was not found
Reflection: 'Fort Monrou' was not found, the closest name is 'Fort Munro'. Retrying with it.

[Step 2/5]
Thought: The input was corrected through reflection, so it should be tried again.
Action: weather("Fort Munro")
Observation: The current temperature in Fort Munro is 9.7°C
Final Answer: The current temperature in Fort Munro is 9.7°C
```

Notice that the spelling was **not** fixed before the tool call. The tool returned an error first, and Reflection corrected the input after seeing that error. That is the self-correction behaviour of this agent.

</details>

---

## 🛠️ Tools

| Tool | Input | What it does | Source |
| --- | --- | --- | --- |
| 🧮 **Calculator** | Math expression | Percentages, powers and basic arithmetic, evaluated safely without `eval()` | Pure Python |
| 🌤️ **Weather** | City name | Current temperature of a city in Pakistan | Open-Meteo API |

---

## ✨ Features

- 🧠 **Hand-built ReAct loop** in pure Python, with no agent framework
- 🔁 **Reflection-based self-correction**: a wrong city spelling or a broken expression is fixed after the error, then retried
- 🛑 **Maximum 5 steps**: the loop always terminates, even if the tool keeps failing
- 🇵🇰 **Pakistan-only weather**: results are filtered so only Pakistani cities are returned
- 🗣️ **English and Roman Urdu queries**: for example `Lahore ka weather` and `25% of 800` both work
- 🛡️ **Safe calculator**: expressions are parsed and evaluated without using `eval()`
- 🧩 **Fallback parser**: if the model output cannot be trusted, a simple rule decides the tool, digits go to the calculator and text goes to weather
- 💻 **Two interfaces**: a command-line version and a Streamlit web version
- 🔒 **Local LLM**: the model runs through Ollama, so no API key is needed

---

## 📁 Project Structure

```text
pure-python-react-agent/
├── main.py         # Command-line entry point
├── app.py          # Streamlit web interface
├── agent.py        # The ReAct loop: Thought, Action, Observation, Reflection
├── parser.py       # Parses the LLM reply and cleans math expressions
├── reflection.py   # Decides how to fix a failed tool input
├── calculator.py   # Calculator tool (safe evaluation)
├── weather.py      # Weather tool (Open-Meteo API, Pakistan only)
├── llm.py          # Talks to the local Ollama model
├── workflow.png    # Workflow chart shown above
└── README.md
```

---

## 🚀 How to Run

**1. Install the required packages**

```bash
pip install requests streamlit
```

**2. Pull the local model in Ollama**

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running, and that the model name matches the one set in `llm.py`.

**3. Run the command-line version**

```bash
python main.py
```

**4. Or run the web version**

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in the browser.

---

## 💬 Sample Queries

| Query | Tool | Expected behaviour |
| --- | --- | --- |
| `Lahore ka weather` | 🌤️ Weather | Returns the current temperature of Lahore |
| `fort monrou` | 🌤️ Weather | Error first, then Reflection corrects it to Fort Munro |
| `dg khan` | 🌤️ Weather | Understood as Dera Ghazi Khan |
| `25% of 800` | 🧮 Calculator | Converted to `25/100*800` and solved |
| `((9876)^2-(9874)^2)/4` | 🧮 Calculator | Powers and brackets are handled |
| `10/0` | 🧮 Calculator | Division-by-zero error is reported instead of crashing |

---

## 🧠 How Reflection Fixes Errors

| Error | Reflection action |
| --- | --- |
| City not found | Retries with the closest matching city name suggested by the API |
| Broken math expression | Cleans the expression and retries |
| Weather API timeout | Retries the request |
| Same input again | Stops the loop instead of repeating the same failed call |

---

## ✅ Conclusion

This project shows that a working agent does not need a heavy framework. A clear **Thought → Action → Observation → Reflection** loop, a strict step limit, and honest error handling are enough to build an agent that selects the right tool, recovers from its own mistakes, and always terminates. Writing every part by hand, from parsing the model output to correcting a misspelled city name, gave a complete understanding of how ReAct agents behave internally, including where they fail and how reflection makes them more reliable.

---

## ⚠️ Limitations

- 🌤️ **Weather is limited to Pakistan** and returns only the current temperature, with no forecast, humidity or rain information.
- 🔤 **Name matching is by similarity**, so a foreign city name that sounds like a Pakistani place may match that place instead of returning an error.
- 🤖 **The local model is small**, so it can occasionally select the wrong tool or invent an input. The fallback parser reduces this, but does not remove it completely.
- ✍️ **Spelling correction depends on the API suggestion and the model guess**, so a very badly misspelled city name may still not be recovered.
- 🧮 **The calculator handles arithmetic, percentages and powers only.** It cannot solve algebra or symbolic mathematics.
- 🎯 **One tool per query** is handled reliably. Long multi-part questions that need several tools in sequence are not fully supported.
- 🧵 **There is no conversation memory.** Every query is treated independently, so follow-up questions cannot refer to previous answers.
- 🌐 **Ollama must be running** for the LLM step, and the weather tool needs an internet connection for the Open-Meteo API.
- 🛑 **The 5-step limit is a safety limit**, so a query that needs more correction attempts than that will stop before reaching a final answer.

---

## 🔮 Future Work

- Add forecast, humidity and rain data to the weather tool
- Support multi-part queries that use more than one tool in sequence
- Add conversation memory for follow-up questions
- Try a larger local model for better tool selection

---

<p align="center">Made with 🐍 Python by our team</p>
