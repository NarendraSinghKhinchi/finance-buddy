import csv 
from pathlib import Path 
from langchain.tools import tool

DATA_FILE = Path(__file__).parent.parent / "data" / "transactions.csv" 

def load_transactions() -> list[dict]:
    with open(DATA_FILE, newline="") as f: 
        rows = list(csv.DictReader(f))
    for row in rows:
        row["amount"] = float(row["amount"])
    return rows 

@tool 
def spending_by_category(month: str, category: str | None = None)-> str:
    """ Total spending for a month, broken down by category. 

    Args: 
        month: Month in YYYY-MM format, e.g. "2026-10". 
        category: Optional single category to filter, e.g. "Food".
    """
    rows = load_transactions() 
    spending = [] 
    for row in rows: 
        if row["date"].startswith(month) and row["amount"] < 0: 
            spending.append(row) 
    
    if category:
        spending = [row for row in spending if row["category"].lower() == category.lower()]

    if not spending: 
        return f"No spending found for month={month}, category={category}."

    totals = {}
    for row in spending:
        cat = row["category"]
        totals[cat] = totals.get(cat, 0) + abs(row["amount"])
    lines = [f"{cat}: {total:.2f}" for cat, total in totals.items()] 
    lines.append(f"TOTAL: {sum(totals.values()):.2f}")

    return "\n".join(lines)