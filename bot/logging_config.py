import logging
import os

def setup_logging(log_file: str = "trading_bot.log"):
    """
    Sets up structured logging for the trading bot.
    Format: timestamp | level | module | message
    """
    # Ensure the log file is in the current working directory or a specified path
    log_format = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    # Set third-party loggers to WARNING to reduce noise
    logging.getLogger("binance").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

logger = logging.getLogger("trading_bot")
