import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=3)

MENU = {
    "espresso": 120,
    "cappuccino": 180,
    "cold brew": 200,
    "croissant": 140,
}

FIELDNAMES = ["customer_name", "item", "qty", "pickup_time", "oat_milk", "total"]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one approved coffee order to the orders CSV file."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    is_new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if is_new:
            writer.writeheader()
        writer.writerow(order)
