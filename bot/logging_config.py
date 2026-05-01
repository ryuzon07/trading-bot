import logging
from logging.handlers import RotatingFileHandler
import os

# call this once at startup
def setup_logging():
    os.makedirs("logs", exist_ok=True)
    
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    
    fmt = logging.Formatter("%(asctime)s  %(levelname)-8s  %(name)s — %(message)s")
    
    # console gets info and up so it doesn't spam the terminal
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(fmt)
    
    # file gets everything including debug traces
    file_handler = RotatingFileHandler(
        "logs/trading_bot.log", 
        maxBytes=5 * 1024 * 1024, 
        backupCount=3
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)
    
    # don't add handlers if they already exist (re-entrant protection)
    if not logger.handlers:
        logger.addHandler(console)
        logger.addHandler(file_handler)
