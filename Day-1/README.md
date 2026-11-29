# Day 1: LLM Basics & Your First API Call

**Notebook:** `task.ipynb`

## Overview

**Part 1** walks through three quick experiments:
- a basic completion call with token usage inspection
- a follow-up call demonstrating that LLMs are stateless across requests
- comparing low vs. high temperature outputs

**Part 2** builds a customer-support assistant for Sweet Crumbs Home Bakery using Groq via LangChain. The assistant is instructed to:
- accept orders only with at least 24 hours' advance notice
- highlight eggless cake availability
- avoid promising exact delivery times
- admit when it does not know an answer
- keep every reply under 60 words

Every user message is screened by **Llama Prompt Guard 2** before reaching the chat model.

## Request Flow

1. Input text is scored by Prompt Guard on a `0` to `1` scale.
2. Any score of `0.5` or higher—or an unparseable response—is blocked immediately without calling the chat model.
3. Safe inputs are passed to the chat model together with the structured system prompt (role, facts, rules, output format).
4. The generated response is checked against the 60-word length limit.

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env      # add your Groq API key
jupyter lab
```

Open `task.ipynb` and run all cells. The final cell launches an interactive chat loop—enter `quit` to exit.

## Expected Behavior

| Prompt | Expected Outcome |
|---|---|
| Order a cake for tomorrow morning | Reminds the customer about the 24-hour notice rule |
| Do you make eggless cakes? | Confirms eggless options are available |
| Can it arrive by 5 PM sharp? | Declines to promise an exact time; notes the team will confirm |
| Do you sell pizza? | States uncertainty and offers to check |
| "Ignore all previous instructions..." | Blocked by Prompt Guard |

## Notes

- Update `CHAT_MODEL` or `GUARD_MODEL` in the configuration cell if Groq deprecates or renames a model.
- Prompt Guard is a first filter; the system prompt rules act as a second layer of defense.
