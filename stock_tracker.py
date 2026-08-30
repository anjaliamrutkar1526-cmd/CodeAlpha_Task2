
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 180
}

print("======================================")
print("       STOCK PORTFOLIO TRACKER")
print("======================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")

number_of_stocks = int(input("\nHow many stocks do you want to add? "))

total_investment = 0
portfolio = []

for i in range(number_of_stocks):

    print(f"\n--- Stock {i + 1} ---")

    stock_name = input("Enter stock name: ").upper()

    if stock_name in stock_prices:

        price = stock_prices[stock_name]

        print(f"Current price of {stock_name}: ₹{price}")

        quantity = int(input("Enter quantity: "))

        investment = price * quantity

        total_investment += investment

        portfolio.append({
            "stock": stock_name,
            "quantity": quantity,
            "price": price,
            "investment": investment
        })

        print(f"Investment in {stock_name}: ₹{investment}")

    else:
        print("Stock not found!")

print("\n======================================")
print("          YOUR PORTFOLIO")
print("======================================")

for item in portfolio:
    print(
        f"{item['stock']} | "
        f"Quantity: {item['quantity']} | "
        f"Price: ₹{item['price']} | "
        f"Investment: ₹{item['investment']}"
    )

print("--------------------------------------")
print(f"TOTAL INVESTMENT: ₹{total_investment}")
print("--------------------------------------")

print("\nThank you for using Stock Portfolio Tracker!")

