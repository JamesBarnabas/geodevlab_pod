import logging
from pathlib import Path

from common import logger

def setup_logger(
        log_directory: str | Path,
        log_file_name: str = "ingestion.log",
        log_level: str = "INFO"
 ) -> logging.Logger:
    # convert the directory path to a Path object
    log_directory = Path(log_directory)
     # create the log directory if it doesn't exist
    log_directory.mkdir(parents=True, exist_ok=True)

    # create the complete log file path
    log_file = log_directory / log_file_name


    # Get a logger for the application
    logger = logging.getLogger("geodevlab_pod2")

    # Set the logging level
    logger.setLevel(log_level.upper())

    # prevent duplicate log messages
    logger.propagate = False

    # Avoid adding dupplicate handlers if the logger already has handlers
   # Remove existing handlers before configuring the logger again
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    # Define the log message format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s" 
    )

     # Write log messages to a file
    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Also display log messages in the terminal
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    # Attach both handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
