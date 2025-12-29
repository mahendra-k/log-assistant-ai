# 🧠 Log Assistant AI

An **AI-powered log analysis assistant** that reads log files for a given date and provides **accurate summaries, insights, and counts** by executing **real code** — not hallucinations.

Built using **smolagents Tool + CodeAgent architecture**, making it reliable, extensible, and production-ready.

---

## ✨ Features

- 📅 **Date-based log reading**
- 🧠 **AI-generated summaries** (real execution, no fake outputs)
- 🛠 **CodeAgent architecture** – executes actual Python code
- 🔍 **Extensible tool-based design**
- ⚡ Fast, lightweight, and easy to customize

---

## 🏗 Architecture Overview


::contentReference[oaicite:0]{index=0}


### Core Components

| Component | Description |
|--------|-------------|
| **smolagents Tool** | Defines structured tools for log access and analysis |
| **CodeAgent** | Executes Python code directly to produce results |
| **Log Reader** | Reads log files by date |
| **Analyzer** | Generates summaries, counts, and insights |

---

## 🔑 Why CodeAgent?

✔ **No hallucinations** – results come from executed code  
✔ **Deterministic output** – same input → same result  
✔ **Safe & debuggable** – ideal for logs, metrics, and monitoring  
✔ **Easy extensibility** – add tools without changing core logic  

---

## 🛠 Tech Stack

- **Python 3.10+**
- **smolagents**
- **CodeAgent**
- Standard Python libraries (`datetime`, `os`, `json`, etc.)

---

