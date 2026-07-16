import csv
from datetime import datetime

# ==============================================
# CodeAlpha Python Internship
# Task 2 - Stock Portfolio Tracker
# ==============================================

# Hardcoded stock prices (USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "MSFT": 410,
    "AMZN": 175,
    "NVDA": 120,
    "META": 495
}


def display_available_stocks():
    """Display available stocks and their prices."""
    print("\nAvailable Stocks")
    print("-" * 35)

    for stock, price in STOCK_PRICES.items():
        print(f"{stock:<10} : ${price}")

    print("-" * 35)


def get_portfolio():
    """Collect stock purchases from user."""

    portfolio = {}

    while True:

        stock = input("\nEnter Stock Symbol (or 'done' to finish): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print("❌ Invalid Stock Symbol.")
            continue

        try:
            quantity = int(input("Enter Quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            portfolio[stock] = portfolio.get(stock, 0) + quantity

        except ValueError:
            print("Please enter a valid integer.")

    return portfolio


def calculate_portfolio(portfolio):
    """Calculate investment details."""

    report = []

    total_investment = 0
    total_shares = 0

    for stock, quantity in portfolio.items():

        price = STOCK_PRICES[stock]
        investment = price * quantity

        report.append({
            "Stock": stock,
            "Price": price,
            "Quantity": quantity,
            "Investment": investment
        })

        total_investment += investment
        total_shares += quantity

    return report, total_shares, total_investment


def display_report(report, total_shares, total_investment):

    print("\n" + "=" * 60)
    print("PORTFOLIO SUMMARY")
    print("=" * 60)

    print(f"{'Stock':<10}{'Price':<10}{'Qty':<10}{'Investment':<15}")

    print("-" * 60)

    for item in report:
        print(
            f"{item['Stock']:<10}"
            f"${item['Price']:<9}"
            f"{item['Quantity']:<10}"
            f"${item['Investment']:<15}"
        )

    print("-" * 60)
    print(f"Total Shares     : {total_shares}")
    print(f"Total Investment : ${total_investment}")
    print("=" * 60)


def save_to_csv(report, total_shares, total_investment):

    filename = "portfolio_report.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["CodeAlpha Internship"])
        writer.writerow(["Portfolio Report"])
        writer.writerow(["Generated On", datetime.now()])
        writer.writerow([])

        writer.writerow(["Stock", "Price", "Quantity", "Investment"])

        for item in report:
            writer.writerow([
                item["Stock"],
                item["Price"],
                item["Quantity"],
                item["Investment"]
            ])

        writer.writerow([])
        writer.writerow(["Total Shares", total_shares])
        writer.writerow(["Total Investment", total_investment])

    print(f"\n✅ Report saved as '{filename}'")


def main():

    print("=" * 60)
    print("📈 Stock Portfolio Tracker")
    print("CodeAlpha Python Internship")
    print("=" * 60)

    display_available_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks entered.")
        return

    report, total_shares, total_investment = calculate_portfolio(portfolio)

    display_report(report, total_shares, total_investment)

    save_to_csv(report, total_shares, total_investment)


if __name__ == "__main__":
    main()