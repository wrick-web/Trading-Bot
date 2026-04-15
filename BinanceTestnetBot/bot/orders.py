from binance.exceptions import BinanceAPIException

class OrderManager:
    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }

            if order_type.upper() == "LIMIT":
                if not price:
                    raise ValueError("Price required for LIMIT")
                params["price"] = price
                params["timeInForce"] = "GTC"

            self.logger.info(f"REQUEST: {side} {order_type} {symbol} Qty:{quantity}")
            
            # Place the order
            response = self.client.create_order(**params)
            
            self.logger.info(f"RESPONSE: ID:{response.get('orderId')} Status:{response.get('status')}")
            return response

        except BinanceAPIException as e:
            self.logger.error(f"API Error: {e.message}")
            return {"error": e.message}
        except Exception as e:
            self.logger.error(f"System Error: {str(e)}")
            return {"error": str(e)}