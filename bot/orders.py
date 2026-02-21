import logging
from typing import Dict, Any, Optional
from .client import BinanceFuturesClient
from .validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price, validate_stop_price,
    ValidationError
)

logger = logging.getLogger("trading_bot.orders")

class OrderManager:
    """
    Logic layer for handling order placement and validation.
    """
    
    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def place_order(self, 
                    symbol: str, 
                    side: str, 
                    order_type: str, 
                    quantity: str, 
                    price: Optional[str] = None, 
                    stop_price: Optional[str] = None) -> Dict[str, Any]:
        """
        Validates input and places the specified order on the Binance Futures Testnet.
        """
        try:
            # 1. Validate inputs
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            order_type = validate_order_type(order_type)
            quantity = validate_quantity(quantity)
            
            # 2. Prepare order parameters
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity
            }
            
            if order_type == 'LIMIT':
                price = validate_price(price, required=True)
                params['price'] = price
                params['timeInForce'] = 'GTC'  # Good Till Cancelled
            elif order_type == 'STOP_MARKET':
                stop_price = validate_stop_price(stop_price, required=True)
                params['stopPrice'] = stop_price
                params['timeInForce'] = 'GTC'
            
            # 3. Place order via client
            logger.info(f"Preparing to place {order_type} {side} order for {symbol} with quantity {quantity}.")
            response = self.client.place_futures_order(**params)
            
            # 4. Extract summary information for printing
            summary = self._summarize_order_response(response)
            return summary
            
        except ValidationError as e:
            logger.error(f"Validation Error: {str(e)}")
            raise
        except Exception as e:
            # Errors already logged in client.py
            raise

    def _summarize_order_response(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extracts key fields from the Binance API response for easy printing.
        """
        return {
            'orderId': response.get('orderId'),
            'status': response.get('status'),
            'symbol': response.get('symbol'),
            'side': response.get('side'),
            'type': response.get('type'),
            'executedQty': response.get('executedQty'),
            'avgPrice': response.get('avgPrice', '0.0'),
            'origQty': response.get('origQty'),
            'price': response.get('price'),
            'stopPrice': response.get('stopPrice'),
            'success': True
        }
