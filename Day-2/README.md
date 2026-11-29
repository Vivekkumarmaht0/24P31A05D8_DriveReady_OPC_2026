# Day 2: Memory, Deterministic Pricing & Error Handling

**Notebook:** `task.ipynb`

## Overview

**Part A: Sweet Crumbs Chatbot**
- retains recent conversation turns
- computes order totals in Python rather than relying on LLM arithmetic
- logs function invocations using a Python decorator
- responds in either English or Telugu
- catches API/network errors gracefully without crashing

**Part B: BrightPage Stationery (Practice)**
- classifies incoming messages into `order`, `inquiry`, or `complaint` via few-shot prompting
- parses free-text order messages into structured JSON

## Implementation Details

- **Memory:** Each API call includes the system prompt plus a sliding window of the last 6 exchanges.
- **Pricing:** When a message mentions items such as "2 chocolate cakes", Python extracts the quantities, calculates the exact subtotal, and injects it as context for the model.
- **Error recovery:** On a failed API call, the unanswered user turn is popped from history and a polite fallback message is returned.
- **Classification & JSON:** Both use `temperature=0`. The classifier validates against the three allowed labels, and the JSON extractor returns `None` if parsing fails.

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env      # add your Groq API key
jupyter lab
```

Open `task.ipynb` and run it from top to bottom. The last cell provides an interactive chat prompt.

## Verification Checklist

- After saying `"My name is Vivek"`, asking `"What was my name again?"` should return `"Vivek"`.
- `"2 chocolate cakes and 3 cupcakes"` should compute `Rs 1360` and `Rs 195`.
- A Telugu query should receive a Telugu response.
- Disconnecting from the internet should produce a friendly error message instead of a stack trace.

## Notes

- Menu prices are sample values—edit `BAKERY_MENU` and `BRIGHTPAGE_CATALOG` as needed.
- Written number words are supported up to ten (`"two cakes"`); larger quantities should be written as digits.
- This notebook uses the `openai` SDK pointed at Groq's OpenAI-compatible endpoint.
