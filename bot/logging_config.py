import logging
import os
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "trading_bot.log")


def setup_logger() -> logging.Logger:
    """Set up and return the trading bot logger."""
    # Create logs directory if it doesn't exist
    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger("trading_bot")

    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # --- File Handler ---
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    ))

    # --- Console Handler (only warnings and above) ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(logging.Formatter(
        fmt="%(levelname)s: %(message)s"
    ))

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


def log_request(logger: logging.Logger, endpoint: str, params: dict):
    """Log an outgoing API request."""
    safe_params = {k: v for k, v in params.items() if k != "signature"}
    logger.info(f"REQUEST  | {endpoint} | params={safe_params}")


def log_response(logger: logging.Logger, endpoint: str, response: dict):
    """Log an incoming API response."""
    logger.info(f"RESPONSE | {endpoint} | data={response}")


def log_error(logger: logging.Logger, context: str, error: Exception):
    """Log an error with context."""
    logger.error(f"ERROR    | {context} | {type(error).__name__}: {error}")


def log_order_placed(logger: logging.Logger, order_type: str, symbol: str, side: str):
    """Log a successful order placement summary."""
    logger.info(f"ORDER    | {order_type} {side} {symbol} placed successfully")