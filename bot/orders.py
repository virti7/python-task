from bot.logging_config import setup_logger

logger = setup_logger()

class OrderManager:
    """
    Manages order execution on Binance Futures Testnet.
    Uses the provided BinanceClient to execute orders.
    """
    def __init__(self, binance_client):
        self.binance_client = binance_client

    def place_market_order(self, symbol, side, quantity):
        """
        Places a market order (BUY or SELL).
        """
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        try:
            response = self.binance_client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.debug(f"Market order response: {response}")
            return response
        except Exception as e:
            logger.error(f"Failed to place MARKET order: {e}", exc_info=True)
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        """
        Places a limit order (BUY or SELL) with Time In Force: GTC.
        """
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        try:
            response = self.binance_client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logger.debug(f"Limit order response: {response}")
            return response
        except Exception as e:
            logger.error(f"Failed to place LIMIT order: {e}", exc_info=True)
            raise

    def place_stop_market_order(self, symbol, side, quantity, stop_price):
        """
        Places a stop market order with the specified stop price.
        """
        logger.info(f"Placing STOP_MARKET order: {side} {quantity} {symbol} trigger @ {stop_price}")
        try:
            response = self.binance_client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP_MARKET",
                quantity=quantity,
                stopPrice=stop_price
            )
            logger.debug(f"Stop market order response: {response}")
            return response
        except Exception as e:
            logger.error(f"Failed to place STOP_MARKET order: {e}", exc_info=True)
            raise
