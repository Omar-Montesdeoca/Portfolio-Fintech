portfolio = [{"ticker": "AAPL", "name": "Apple", "price": 22, "quantity": 30000}, 
             {"ticker": "GOOG", "name": "Google", "price": 12, "quantity": 20000}, 
             {"ticker": "TSLA", "name": "Tesla", "price": 10, "quantity": 15000}, 
             {"ticker": "AMZN", "name": "Amazon", "price": 15, "quantity": 10000}, 
             {"ticker": "MSFT", "name": "Microsoft", "price": 18, "quantity": 5000}]
while True:
    print("--- INVESTMENT PORTFOLIO DASHBOARD ---")
    print("a. See the currently portfolio")
    print("b. Add/buy assets")
    print("c. Calculate the total value of the portfolio")
    print("d. Exit")
    final_option = input("What do you need?: ").strip()
    if final_option == "a":
        print("Currently portfolio:")
        if not portfolio:
            print("Your currently portfolio is empty")
        else:
            for stock in portfolio:
                print(f"Ticker: {stock['ticker']}, Name: {stock['name']}, Price: {stock['price']:.2f}€, Quantity: {stock['quantity']}")
    elif final_option == "b":
        print("Add new assets: ")
        stock_ticker = (input("Enter the stock ticker: ").strip().upper())
        stock_name = (input("Enter the stock name: ").strip().upper())
        while True:
            try:
                stock_price = float(input("Enter the stock price: "))
                stock_quantity = float(input("Enter the stock quantity: "))
                if stock_price > 0 and stock_quantity > 0:
                    break
                else:
                    print("Price and quantity must be positive. Please try again.")
            except ValueError:
                print("Please enter valid numeric values for price and quantity.")
        portfolio.append({"ticker": stock_ticker, "name": stock_name, "price": stock_price, "quantity": stock_quantity})
        print(f"Added {stock_quantity} shares of {stock_name} ({stock_ticker}) at {stock_price:.2f}€ each.")

    elif final_option == "c":
        total_value = 0
        for stock in portfolio:
            total_value += stock['quantity'] * stock['price']
        print(f"The total value is: {total_value:.2f}€")
    elif final_option == "d":
        print("Thank you for using FinTech CLI. Goodbye!")
        break
    else:
        print("Invalid option. Please choose a valid option (a, b, c, or d).")