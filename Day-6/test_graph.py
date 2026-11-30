import csv
import os
import uuid
from langgraph.types import Command
from graph import graph


def count_csv_rows(path: str = "data/orders.csv") -> int:
    if not os.path.exists(path):
        return 0
    with open(path, "r", encoding="utf-8") as f:
        return sum(1 for _ in csv.DictReader(f))


def run_order(message: str, decision: str) -> dict:
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    result = graph.invoke({"message": message}, config)
    assert "__interrupt__" in result, f"Expected interrupt, got: {result}"
    print("Interrupt payload:", result["__interrupt__"][0].value)
    final_result = graph.invoke(Command(resume=decision), config)
    return final_result


def main() -> None:
    if os.path.exists("data/orders.csv"):
        os.remove("data/orders.csv")

    print("=== TEST 1: YES PATH ===")
    res_yes = run_order(
        "Hi, I'm Aarav. Can I get 2 cappuccinos with oat milk for 5pm?",
        "yes",
    )
    print("Reply:", res_yes["reply"])
    assert res_yes["approved"] is True
    assert "Confirmed, Aarav!" in res_yes["reply"]
    assert count_csv_rows() == 1, f"Expected 1 row, got {count_csv_rows()}"

    print("\n=== TEST 2: NO PATH ===")
    res_no = run_order(
        "Hey, Priya here. 3 cold brews for 7pm please.",
        "no",
    )
    print("Reply:", res_no["reply"])
    assert res_no["approved"] is False
    assert "can't confirm" in res_no["reply"]
    assert count_csv_rows() == 1, f"Expected 1 row after decline, got {count_csv_rows()}"

    print("\nAll tests passed! Final CSV row count:", count_csv_rows())


if __name__ == "__main__":
    main()
