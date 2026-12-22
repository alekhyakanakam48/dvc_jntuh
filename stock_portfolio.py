import csv
# Hardcoded stock prices

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}
portfolio = []
total_investment = 0
print("=" * 45)
print(" STOCK PORTFOLIO TRACKER")
print("=" * 45)
while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue
    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue
    price = stock_prices[stock_name]

    investment = price * quantity

    total_investment += investment

    portfolio.append([stock_name, price, quantity, investment])

    print("Investment for", stock_name, "=", investment)
    print("\n" + "=" * 45)
print("          PORTFOLIO SUMMARY")
print("=" * 45)

print("Stock\tPrice\tQuantity\tInvestment")

for stock in portfolio:
    print(stock[0], "\t", stock[1], "\t",
          stock[2], "\t\t", stock[3])

print("-" * 45)

print("Total Investment = $", total_investment)
with open("portfolio.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Stock Name", "Price", "Quantity", "Investment"])

    writer.writerows(portfolio)

    writer.writerow(["", "", "Total Investment", total_investment])

print("\nPortfolio saved successfully in portfolio.csv")

print("=" * 45)
with open("portfolio.txt", "w") as file:

    file.write("=" * 60 + "\n")
    file.write("             STOCK PORTFOLIO TRACKER\n")
    file.write("=" * 60 + "\n\n")

    file.write(f"{'Stock':<12}{'Price':<12}{'Quantity':<15}{'Investment':<12}\n")
    file.write("-" * 60 + "\n")

    for stock in portfolio:
        file.write(f"{stock[0]:<12}{stock[1]:<12}{stock[2]:<15}{stock[3]:<12}\n")

    file.write("-" * 60 + "\n")
    file.write(f"\nTotal Investment: ${total_investment}\n")

    file.write("=" * 60 + "\n")

print("Portfolio saved successfully in portfolio.txt")