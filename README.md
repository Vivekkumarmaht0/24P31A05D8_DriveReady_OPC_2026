# Sweet Crumbs AI Support Assistant

A five-day, incremental customer-support assistant for a small home bakery. Starting from a single LLM prompt, it evolves step by step into a tool-using agent that logs validated orders and answers FAQs from a vector knowledge base.

Developed as part of the One Person Company AI Agents course (23 Nov – 5 Dec 2026).

## Repository Overview

| Day | Module | Key Concepts |
|:---:|---|---|
| 1 | [LLM fundamentals & bakery bot](./Day-1/) | API calls, token accounting, temperature, system prompts, prompt-injection guard |
| 2 | [Stateful chat & pricing](./Day-2/) | Conversation memory, Python-side pricing, logging decorators, English/Telugu support, JSON extraction |
| 3 | [Chains, CSV evaluation & first agent](./Day-3/) | LCEL chains, CSV test suites, prompt v1 vs. v2, introducing `create_agent` |
| 4 | [Tool-calling order agent](./Day-4/) | Custom tools, Pydantic validation, order logging to CSV and Google Sheets |
| 5 | [Knowledge-base RAG agent](./Day-5/) | ChromaDB vector store, semantic retrieval, isolated per-user session memory |

Each day's folder contains a `task.ipynb` notebook and a dedicated README, along with a parallel practice exercise for a second business (stationery store on Days 2–4, coffee shop on Day 5).

## Getting Started

Requires Python 3.10+ and a free [Groq](https://console.groq.com) API key.

```bash
cd Day-1                         # or any Day folder
pip install -r requirements.txt
pip install jupyterlab
cp .env.example .env             # add your API key inside .env
jupyter lab
```

Open `task.ipynb` and execute the cells sequentially from top to bottom.

| Environment Variable | Scope | Description |
|---|---|---|
| `GROQ_API_KEY` | All days | Groq API key (required) |
| `GOOGLE_SHEET_ID` | Day 4 | Target Google Sheet ID for order sync (optional) |
| `GOOGLE_SERVICE_ACCOUNT_FILE` | Day 4 | Path to Google service-account JSON key (optional) |

`.env` is excluded via `.gitignore` so credentials stay local.

## Design Highlights

- **Deterministic pricing:** All item totals and discounts are computed in Python; the LLM only communicates the numbers.
- **Fail-closed safety:** If Prompt Guard returns an unexpected or unparseable output, the user input is blocked by default.
- **Validated persistence:** Orders pass Pydantic validation before being written to a local CSV (and optionally synced to Google Sheets).
- **Session isolation:** Each customer receives an independent chat history, and automated tests run in clean sessions.
- **Measurable prompts:** CSV test cases with expected keyword checks turn prompt iterations into concrete pass-rate comparisons.

## Folder Layout

```text
Day-1/  task.ipynb  README.md  requirements.txt  .env.example
Day-2/  task.ipynb  README.md  requirements.txt  .env.example
Day-3/  task.ipynb  tests.csv  brightpage_tests.csv  README.md  requirements.txt  .env.example
Day-4/  task.ipynb  README.md  requirements.txt  .env.example
Day-5/  task.ipynb  test.csv  README.md  requirements.txt  .env.example
README.md
```

All menu prices, store hours, and FAQ entries are sample data defined inside the notebooks.

## Stack

Python, LangChain, Groq, Pydantic, ChromaDB, gspread.
