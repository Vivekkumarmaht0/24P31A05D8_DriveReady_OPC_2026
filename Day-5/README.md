# Day 5: RAG with ChromaDB, Search Tools & Session Memory

**Notebook:** `task.ipynb`

## Overview

Instead of hardcoding every FAQ in the system prompt, the agent retrieves answers from a vector knowledge base:
- indexes FAQ entries in ChromaDB and queries them by semantic similarity
- exposes retrieval as a tool the agent can invoke on demand
- isolates conversation memory per customer session ID
- evaluates CSV test cases using a fresh session for each question
- declines to guess when the knowledge base lacks an answer
- **Practice:** a second RAG agent for a coffee shop with 15 FAQ facts

All knowledge-base facts are defined directly in the notebook (12 for the bakery, 15 for the coffee shop), avoiding external file dependencies.

## Files

| File | Description |
|---|---|
| `task.ipynb` | Knowledge bases, search tool, session-aware agents, and tests |
| `test.csv` | Bakery FAQ test cases with expected keywords (`\|` for alternatives) |

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env      # add your Groq API key
jupyter lab
```

Open `task.ipynb`. The first run downloads ChromaDB's default embedding model (requires internet). Section 1 (semantic search) runs locally without an API key; the remaining sections require `GROQ_API_KEY`.

## What to Observe

1. **Semantic retrieval:** `"Can I pay using a phone app?"` matches the UPI payment fact despite different wording.
2. **Session isolation:** After `Vivek` and `Neha` introduce themselves in separate sessions, asking `"What is my name?"` returns each user's own name.
3. **Independent tests:** Each CSV test case runs in its own session so test order has no side effects.
4. **Out-of-scope handling:** `"Do you sell pizza?"` triggers an `"I'll check with the owner"` style response rather than hallucination.
5. **Practice exercise:** The coffee shop agent remembers that `Aarav` is a student when asked about discounts, while a brand-new session does not know his name.

## Notes

- Both session history (a Python dict) and the in-memory Chroma client reset on kernel restart. Use `chromadb.PersistentClient(path=...)` to persist embeddings on disk.
- The search tool returns the top 2 matches without a distance cutoff, so the system prompt instructs the model to ignore irrelevant hits. Adding a similarity threshold is a natural next improvement.
- The Day 4 order-logging tool is omitted here to keep the focus on retrieval and session memory.
- All facts, prices, and store policies are sample data.
