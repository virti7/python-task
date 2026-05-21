import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger

logger = setup_logger()

class BinanceClient:
    """
    Wraps the python-binance Client configured for Binance Futures Testnet.
    Loads API credentials from the environment.
    """
    def __init__(self):
        # Load environment variables from .env file
        load_dotenv()
        
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.warning("Binance API credentials missing from environment. Live calls will fail.")
            
        logger.debug("Initializing Binance Client with testnet=True")
        
        # Initialize the underlying python-binance client with testnet=True
        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )
        
        # Explicitly setting the futures base URL to testnet if not done by python-binance
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        logger.debug(f"Futures URL set to: {self.client.FUTURES_URL}")
