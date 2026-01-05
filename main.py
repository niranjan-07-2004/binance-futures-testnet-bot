from dotenv import load_dotenv
import os
import logging

from bot.basic_bot import BasicBot
from bot.cli import get_user_input
from bot.logger import setup_logger


def main():
    # Load environment variables from .env
    load_dotenv(dotenv_path=".env")

    # Setup logger
    logger = setup_logger()

    # Read API credentials
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    # ===== DEBUG CHECK (TEMPORARY) =====
    print("DEBUG API_KEY:", api_key)
    print("DEBUG API_SECRET:", api_secret)
    # ==================================

    # Safety check
    if not api_key or not api_secret:
        print("ERROR: API_KEY or API_SECRET not loaded from .env file")
        return

    # Initialize bot
    bot = BasicBot(api_key, api_secret, testnet=True)

    # Get user input
    symbol, side, order_type, quantity, price = get_user_input()

    try:
        if order_type == "MARKET":
            order = bot.place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            order = bot.place_limit_order(symbol, side, quantity, price)
        else:
            print("Invalid order type")
            return

        print("\n✅ Order placed successfully!")
        print(order)

    except Exception as e:
        logging.error(f"Order failed: {e}")
        print("\n❌ Order failed:", e)


if __name__ == "__main__":
    main()
