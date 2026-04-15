import logging
from pathlib import Path

# This ensures the log file is created in the main project folder
LOG_FILE = Path(__file__).resolve().parent.parent / "bot_activity.log"

def setup_logging():
    logger = logging.getLogger("binance_bot")
    logger.setLevel(logging.INFO)
    
    # Prevent duplicate handlers if the function is called twice
    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

        # File Handler
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(formatter)

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger