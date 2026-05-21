import sys
import argparse
import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

# Initialize logger
logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet (USDT-M) Trading Bot CLI",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument("--symbol", required=True, type=str, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, type=str, choices=["BUY", "SELL"], help="Order side (BUY or SELL)")
    parser.add_argument("--order-type", required=True, type=str, choices=["MARKET", "LIMIT", "STOP_MARKET"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Price (required for LIMIT orders)")
    parser.add_argument("--stop-price", type=float, default=None, help="Stop price (required for STOP_MARKET orders)")

    args = parser.parse_args()

    # 1. Validate inputs
    try:
        validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )
    except ValueError as ve:
        # Catch validator ValueError and print user-friendly message
        print(f"Validation Error: {ve}")
        logger.error(f"Validation failed: {ve}")
        sys.exit(1)

    # Print Order Request Summary
    print("\n--- Order Request Summary ---")
    print(f"Symbol:      {args.symbol}")
    print(f"Side:        {args.side}")
    print(f"Type:        {args.order_type}")
    print(f"Quantity:    {args.quantity}")
    if args.order_type == "LIMIT":
        print(f"Price:       {args.price}")
    elif args.order_type == "STOP_MARKET":
        print(f"Stop Price:  {args.stop_price}")
    print("-----------------------------\n")

    # 2. Initialize Binance client & Order Manager
    try:
        client_wrapper = BinanceClient()
        order_manager = OrderManager(client_wrapper)
    except Exception as e:
        print(f"Failed to initialize Binance Client: {e}")
        logger.exception("Initialization error")
        sys.exit(1)

    # 3. Place the order
    try:
        response = None
        if args.order_type == "MARKET":
            response = order_manager.place_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.quantity
            )
        elif args.order_type == "LIMIT":
            response = order_manager.place_limit_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.quantity,
                price=args.price
            )
        elif args.order_type == "STOP_MARKET":
            response = order_manager.place_stop_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.quantity,
                stop_price=args.stop_price
            )

        if response:
            # Print Order Response Details
            order_id = response.get("orderId", "N/A")
            status = response.get("status", "N/A")
            executed_qty = response.get("executedQty", "0.0")
            avg_price = response.get("avgPrice", "0.0")

            print("--- Order Response Details ---")
            print(f"Order ID:      {order_id}")
            print(f"Status:        {status}")
            print(f"Executed Qty:  {executed_qty}")
            print(f"Avg Price:     {avg_price}")
            print("------------------------------")
            print("Order placed successfully!")
            logger.info(f"Order placed successfully: ID={order_id}, Status={status}")

    except BinanceAPIException as api_ex:
        # Catch BinanceAPIException and log details
        err_msg = f"Binance API Error: Code={api_ex.code}, Message={api_ex.message}"
        print(f"Order failed: {err_msg}")
        logger.error(f"BinanceAPIException encountered: {err_msg}", exc_info=True)
        sys.exit(1)
        
    except BinanceRequestException as req_ex:
        # Catch BinanceRequestException (network issues)
        err_msg = f"Binance Network/Request Error: {req_ex}"
        print(f"Order failed: {err_msg}")
        logger.error(f"BinanceRequestException encountered: {err_msg}", exc_info=True)
        sys.exit(1)
        
    except Exception as ex:
        # Generic exceptions
        err_msg = f"Unexpected Error: {ex}"
        print(f"Order failed: {err_msg}")
        logger.error(f"Unexpected exception: {err_msg}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
