from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, MENU, save_order


class CoffeeOrder(BaseModel):
    """Structured order handed off from Front Desk to Barista Operations."""

    customer_name: str = Field(description="Customer's first name")
    item: Literal["espresso", "cappuccino", "cold brew", "croissant"] = Field(
        description="Menu item"
    )
    qty: int = Field(description="How many", ge=1)
    pickup_time: str = Field(description="Pickup time as the customer said it")
    oat_milk: bool = Field(description="True if the customer asked for oat milk")


class CoffeeShopState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(CoffeeOrder)


def front_desk(state: CoffeeShopState) -> dict:
    """Front Desk (talks to customer): parse the message into a priced draft order."""
    order = extractor.invoke(state["message"])
    return {
        "order": {
            **order.model_dump(),
            "total": MENU[order.item] * order.qty,
        }
    }


def manager_approval(state: CoffeeShopState) -> dict:
    """Pause execution and ask the shop manager to approve or reject the draft."""
    decision = interrupt({"question": "Approve this order?", "order": state["order"]})
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def barista_ops(state: CoffeeShopState) -> dict:
    """Barista Operations (records & acts): persist the approved order and confirm."""
    o = state["order"]
    save_order(o)
    return {
        "reply": (
            f"Confirmed, {o['customer_name']}! {o['qty']} x {o['item']} "
            f"for {o['pickup_time']} (oat_milk={o['oat_milk']}), Rs {o['total']}."
        )
    }


def decline(state: CoffeeShopState) -> dict:
    """Notify the customer when the manager declines the order."""
    return {
        "reply": "Sorry, we can't confirm this order right now. The manager will contact you shortly."
    }


def after_approval(state: CoffeeShopState) -> str:
    return "barista_ops" if state["approved"] else "decline"


builder = StateGraph(CoffeeShopState)
builder.add_node("front_desk", front_desk)
builder.add_node("manager_approval", manager_approval)
builder.add_node("barista_ops", barista_ops)
builder.add_node("decline", decline)

builder.add_edge(START, "front_desk")
builder.add_edge("front_desk", "manager_approval")
builder.add_conditional_edges(
    "manager_approval",
    after_approval,
    {"barista_ops": "barista_ops", "decline": "decline"},
)
builder.add_edge("barista_ops", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
