def get_user_input():
    symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
    side = input("Buy or Sell: ").upper()
    order_type = input("Market or Limit: ").upper()
    quantity = float(input("Quantity: "))

    price = None
    if order_type == "LIMIT":
        price = float(input("Limit Price: "))

    return symbol, side, order_type, quantity, price
