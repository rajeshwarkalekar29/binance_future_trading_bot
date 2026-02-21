import os
import logging
from typing import Dict, Any, Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException

logger = logging.getLogger("trading_bot.client")

class BinanceFuturesClient:
    """
    Wrapper for Binance Futures (USDT-M) API interactions using python-binance.
    Uses the testnet base URL for all interactions.
    """
    
    TESTNET_URL = "https://testnet.binancefuture.com/fapi"

    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        """
        Initializes the Binance client with credentials from environment variables.
        """
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API key or secret missing from environment variables.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set.")
        
        try:
            # Initialize the client and specify the testnet URL for futures
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            # Override futures URL to be sure it points to the correct testnet endpoint
            self.client.FUTURES_URL = self.TESTNET_URL
            logger.info("Successfully initialized Binance Futures Testnet client.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance client: {str(e)}")
            raise

    def place_futures_order(self, **params) -> Dict[str, Any]:
        """
        Places an order on the Binance Futures (USDT-M) testnet.
        """
        logger.info(f"Sending order request: {params}")
        try:
            response = self.client.futures_create_order(**params)
            logger.info(f"Order placed successfully. Response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            raise
        except RequestException as e:
            logger.error(f"Network error occurred: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred: {str(e)}")
            raise
