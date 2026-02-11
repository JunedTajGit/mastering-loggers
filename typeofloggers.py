import logging

logger = logging.getLogger(__name__)

logger.debug("This is a debug message")
logger.info("This is an info message")
logger.warning("This is a warning message")
logger.error("This is an error message")
logger.critical("This is a critical message")

try:
    raise ValueError("This is a value error")
except ValueError:
    logger.exception("This is an exception message")

# with default formatting
