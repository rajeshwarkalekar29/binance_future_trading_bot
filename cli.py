import argparse
import sys
import os
import logging
from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import ValidationError
from binance.exceptions import BinanceAPIException

logger = logging.getLogger("trading_bot.cli")

def parse_arguments():
    """
    Parses CLI arguments using argparse.
    """
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    
    parser.add_argument("--symbol", type=str, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, choices=["BUY", "SELL"], required=True, help="Trade side (BUY/SELL)")
    parser.add_argument("--type", type=str, choices=["MARKET", "LIMIT", "STOP_MARKET"], required=True, help="Order type (MARKET/LIMIT/STOP_MARKET)")
    parser.add_argument("--quantity", type=str, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=str, help="Price for LIMIT orders")
    parser.add_argument("--stop_price", type=str, help="Stop price for STOP_MARKET orders")
    
    return parser.parse_args()

def print_summary(summary):
    """
    Prints a clean, formatted summary of the order request and response.
    """
    print("\n" + "="*50)
    print("ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"Symbol:      {summary.get('symbol')}")
    print(f"Side:        {summary.get('side')}")
    print(f"Order Type:  {summary.get('type')}")
    print(f"Quantity:    {summary.get('origQty')}")
    if summary.get('price'):
        print(f"Price:       {summary.get('price')}")
    if summary.get('stopPrice'):
        print(f"Stop Price:  {summary.get('stopPrice')}")
    
    print("\n" + "="*50)
    print("ORDER RESPONSE DETAILS")
    print("="*50)
    print(f"OrderID:      {summary.get('orderId')}")
    print(f"Status:       {summary.get('status')}")
    print(f"Executed Qty: {summary.get('executedQty')}")
    print(f"Avg Price:    {summary.get('avgPrice')}")
    print("="*50)
    print("SUCCESS: Order placed successfully.")
    print("="*50 + "\n")

def main():
    """
    Main entry point for the CLI.
    """
    # 1. Setup logging
    setup_logging()
    
    # 2. Parse arguments
    args = parse_arguments()
    
    try:
        # 3. Initialize components
        client = BinanceFuturesClient()
        order_manager = OrderManager(client)
        
        # 4. Place the order
        summary = order_manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )
        
        # 5. Print output
        print_summary(summary)
        
    except ValidationError as e:
        print(f"\nVALIDATION ERROR: {str(e)}")
        sys.exit(1)
    except BinanceAPIException as e:
        print(f"\nBINANCE API ERROR: {e.status_code} - {e.message}")
        sys.exit(1)
    except Exception as e:
        print(f"\nUNEXPECTED ERROR: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
