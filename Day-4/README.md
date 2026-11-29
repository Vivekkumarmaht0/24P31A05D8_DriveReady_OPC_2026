# Day 4: Tool-Calling Agents, Pydantic & Order Logging

**Notebook:** `task.ipynb`

## Overview

**Sweet Crumbs Agent** equipped with three tools: `get_price`, `is_open`, and `log_order`.

**BrightPage Stationery Agent (Practice)** equipped with `quote_stationery` (10% bulk discount for 10+ units of one item; free delivery above Rs 500, otherwise Rs 40) and `log_stationery_order`.

Additional topics covered:
- Pydantic schema validation before persisting any order
- inspecting step-by-step agent traces (human message -> tool call -> tool result -> final reply)
- a break-it experiment showing how tool names and docstrings affect tool selection
- edge-case checks ensuring invalid orders do not modify the CSV file

## How to Run

```bash
pip install -r requirements.txt
cp .env.example .env      # add your Groq API key
jupyter lab
```

Open `task.ipynb` and run all cells sequentially. Recorded orders are saved to `sweet_crumbs_orders.csv` and `brightpage_orders.csv` (both are git-ignored).

## What to Observe

1. **Trace inspection:** Asking about Sunday hours alongside item prices should trigger both `is_open` and `get_price`.
2. **Break-it test:** With a descriptive name and docstring, the agent reliably calls `get_price`. Renamed to `tool1` with `"does stuff"`, it often skips the tool.
3. **Edge cases:** Requests for an unavailable item (donut), a missing date, or quantity `0` should return helpful feedback while keeping the CSV row count unchanged.
4. **Valid order:** A complete order request appends exactly one row to the CSV.

## Optional: Google Sheets Sync

Orders are always written to the local CSV first. To mirror them to Google Sheets as well:

1. Create a Google Cloud project, enable the **Google Sheets API**, and generate a **service account** JSON key (store it outside this repository).
2. Create a Google Sheet and share it with the service account email as an Editor.
3. Copy the Sheet ID from its URL (the segment between `/d/` and `/edit`).
4. Add both values to `.env`:

```env
GOOGLE_SHEET_ID=<sheet id>
GOOGLE_SERVICE_ACCOUNT_FILE=<path to the json key>
```

Separate worksheets (`"Sweet Crumbs Orders"` and `"BrightPage Orders"`) are created automatically on first write. If the Sheets API call fails, a warning is printed while the local CSV write still succeeds. Never commit your JSON key or Sheet ID.

## Notes

- If the agent logs an order prematurely, tighten the confirmation instructions in `BAKERY_PROMPT`.
- Prices, hours, discount thresholds, and delivery fees are sample values.
- Validation occurs at two levels: tool parameter types first, followed by Pydantic model constraints (e.g., `quantity >= 1`).
