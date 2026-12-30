"""Module 6 practice 2: School shop report"""

import csv
from pathlib import Path

FOLDER = Path(__file__).parent
SALES = FOLDER.parent / "sales.csv"           # one folder up from here
OUTPUT = FOLDER / "output"


def load_sales():
    """Return the sales with real numbers, and the money made for each row."""
    sales = []
    with open(SALES, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row["quantity"] = int(row["quantity"])
            row["money"] = row["quantity"] * float(row["price"])
            sales.append(row)
    return sales


def total_by(sales, group, column):
    """Add up a column for each group, such as the money for each day."""
    totals = {}
    for sale in sales:
        name = sale[group]
        totals[name] = totals.get(name, 0) + sale[column]
    return totals


def main():
    sales = load_sales()
    print(f"Total: ${sum(sale['money'] for sale in sales):.2f}")

    by_day = total_by(sales, "day", "money")
    best_day = max(by_day, key=by_day.get)
    print(f"Best day: {best_day} (${by_day[best_day]:.2f})")

    money = total_by(sales, "item", "money")
    quantity = total_by(sales, "item", "quantity")
    ranked = sorted(money, key=money.get, reverse=True)

    OUTPUT.mkdir(exist_ok=True)
    with open(OUTPUT / "summary.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["item", "quantity", "money"])
        for item in ranked:
            print(f"{item:9} {quantity[item]:2} sold  ${money[item]:.2f}")
            writer.writerow([item, quantity[item], money[item]])


if __name__ == "__main__":
    main()
