import questionary
from bot.client import BinanceTestnetClient
from bot.orders import OrderManager
from bot.logging_config import setup_logging

def main():
    logger = setup_logging()
    logger.info("--- Trading Bot Session Started ---")

    try:
        bot_client = BinanceTestnetClient().get_client()
        manager = OrderManager(bot_client, logger)

        symbol = questionary.text("Symbol (e.g., BTCUSDT):", default="BTCUSDT").ask()
        side = questionary.select("Side:", choices=["BUY", "SELL"]).ask()
        order_type = questionary.select("Type:", choices=["MARKET", "LIMIT"]).ask()
        qty = questionary.text("Quantity:", default="0.01").ask()
        
        price = None
        if order_type == "LIMIT":
            price = questionary.text("Limit Price:").ask()

        response = manager.place_order(symbol, side, order_type, qty, price)
        
        if "error" in response:
            print(f"\n❌ FAILED: {response['error']}")
        else:
            print(f"\n✅ SUCCESS!")
            print(f"Order ID: {response.get('orderId')}")
            print(f"Status: {response.get('status')}")

    except Exception as e:
        print(f"CRITICAL ERROR: {e}")

if __name__ == "__main__":
    main()