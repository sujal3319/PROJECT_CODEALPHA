import yfinance as yf
from prettytable import PrettyTable

# Define a structure for your portfolio
portfolio = []

def add_stock():
    symbol = input("Enter stock symbol (e.g., AAPL): ").upper()
    shares = float(input("Enter number of shares: "))
    buy_price = float(input("Enter buy price per share: "))

    portfolio.append({
        "symbol": symbol,
        "shares": shares,
        "buy_price": buy_price
    })

def fetch_current_price(symbol):
    try:
        stock = yf.Ticker(symbol)
        current_price = stock.history(period='1d')['Close'][0]
        return round(current_price, 2)
    except Exception as e:
        print(f"Error fetching price for {symbol}: {e}")
        return None

def show_portfolio():
    table = PrettyTable()
    table.field_names = [
        "Stock", "Shares", "Buy Price", "Current Price",
        "Total Invested", "Current Value", "P/L"
    ]

    total_invested = 0
    total_value = 0

    for stock in portfolio:
        current_price = fetch_current_price(stock["symbol"])
        if current_price is None:
            continue

        invested = stock["shares"] * stock["buy_price"]
        current_value = stock["shares"] * current_price
        profit_loss = current_value - invested

        total_invested += invested
        total_value += current_value

        table.add_row([
            stock["symbol"],
            stock["shares"],
            f"${stock['buy_price']:.2f}",
            f"${current_price:.2f}",
            f"${invested:.2f}",
            f"${current_value:.2f}",
            f"${profit_loss:.2f}"
        ])

    print("\n📊 Your Portfolio:\n")
    print(table)
    print(f"\n💼 Total Invested: ${total_invested:.2f}")
    print(f"📈 Current Value: ${total_value:.2f}")
    print(f"💰 Overall P/L: ${total_value - total_invested:.2f}\n")

# === Main Menu ===
def main():
    while True:
        print("=== Stock Portfolio Tracker ===")
        print("1. Add Stock")
        print("2. Show Portfolio")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_stock()
        elif choice == '2':
            show_portfolio()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")

if __name__ == "__main__":
    main()
