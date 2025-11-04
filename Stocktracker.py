# Simple Stock Portfolio Tracker

# Hardcoded stock prices (as required)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 300,
    "AMZN": 130
}

portfolio = {}  # To store user-entered stock quantity

print("📊 Welcome to Stock Portfolio Tracker")
print("Available Stocks and Prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter stock details to calculate total investment.")
print("Press 'Enter' without typing anything when finished.\n")

# User Input section
while True:
    stock_name = input("Enter Stock Symbol (e.g., AAPL): ").upper()

    if stock_name == "":
        break

    if stock_name not in stock_prices:
        print("❗ Invalid stock name! Please choose from the list.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    except ValueError:
        print("❗ Please enter a valid number for quantity!")
        continue

# ---------- Calculate total investment ----------
total_value = 0
summary_lines = []  # store lines to write in file

print("\n🧾 Portfolio Summary:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value
    line = f"{stock} - {qty} shares -> ${value}"  # <-- changed → to ->
    summary_lines.append(line)
    print(line)

print(f"\n💰 Total Investment Value: ${total_value}")

# ---------- Save to file (no Unicode issues) ----------
with open("portfolio_summary.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("===================\n")
    for line in summary_lines:
        file.write(line + "\n")
    file.write(f"\nTotal Investment Value: ${total_value}\n")

print("\n✅ Summary saved successfully to 'portfolio_summary.txt'")
print("✅ Thank you for using Stock Portfolio Tracker!")
