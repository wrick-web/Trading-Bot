import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceTestnetClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or "paste" in self.api_key:
            raise ValueError("Invalid API Keys in .env file!")

        # Initialize client for testnet
        self.client = Client(self.api_key, self.api_secret)
        self.client.API_URL = 'https://testnet.binance.vision/api'

    def get_client(self):
        return self.client