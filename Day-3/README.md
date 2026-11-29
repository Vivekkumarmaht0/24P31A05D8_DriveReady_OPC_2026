# Day 3: LCEL Chains, CSV Testing & First Agent

**Notebook:** `task.ipynb`

## Overview

- composes a LangChain chain using `prompt | model | parser`
- attaches conversation history with `MessagesPlaceholder`
- executes automated CSV test suites (question + expected keyword)
- benchmarks prompt `v1` vs. `v2` across low and high temperatures
- summarizes when to use plain Python, a single LLM call, or an agent
- builds a first tool-calling agent with `create_agent` and compares it against a plain chain

## Files

| File | Description |
|---|---|
| `task.ipynb` | Main notebook covering chains, evaluations, and agent comparison |
| `tests.csv` | 10 test cases for Sweet Crumbs Bakery |
| `brightpage_tests.csv` | 6 test cases for BrightPage Stationery (practice) |

Each CSV has two columns: `question` and `must_include`. A case passes when the reply contains the target keyword (case-insensitive). Multiple valid keywords can be separated by `|`, such as `check|not sure`.

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env      # add your Groq API key
jupyter lab
```

Open `task.ipynb` and run all cells. The bakery benchmark makes roughly 50 LLM calls with short pauses between them; if you hit a rate limit, wait briefly and re-run the cell.

## What to Observe

- The memory demo should recall the customer's name on the second turn.
- The comparison table reports pass rates by prompt version and temperature (`v2` at low temperature is typically most consistent).
- At `temperature=1.0`, phrasing varies noticeably more across runs.
- The plain chain estimates totals on its own, whereas the agent invokes `get_price` per item, visible in the printed trace.
- Failing test cases print both the expected keyword and the model's actual reply for easier debugging.

## Notes

- Keyword matching is intentionally simple; add synonyms with `|` if valid answers use different phrasing.
- LangChain prompt templates treat `{` and `}` as variables, so avoid literal braces in prompt strings.
- `create_agent` requires `langchain` 1.x.
