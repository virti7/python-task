import os
import logging

def setup_logger():
    """
    Sets up a logger that logs to both console (INFO level) and a file (DEBUG level).
    Format: timestamp | level | module | message
    """
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)
    
    # Avoid adding handlers multiple times if setup_logger is called repeatedly
    if logger.handlers:
        return logger

    # Log format
    log_format = "%(asctime)s | %(levelname)s | %(module)s | %(message)s"
    formatter = logging.Formatter(log_format, datefmt="%Y-%m-%d %H:%M:%S")

    # Console Handler (INFO level)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Ensure logs directory exists relative to the project root
    # Using absolute path resolution based on where this config file is located
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logs_dir = os.path.join(project_root, "logs")
    os.makedirs(logs_dir, exist_ok=True)
    
    log_file_path = os.path.join(logs_dir, "trading_bot.log")

    # File Handler (DEBUG level)
    file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
