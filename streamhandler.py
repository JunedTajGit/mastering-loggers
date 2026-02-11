import logging
import Employeefilehandler

# handing a case of standard output logging for debug
# log file logging for Error and other level types.

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s:%(levelname)s:%(name)s:%(message)s")

file_handler = logging.FileHandler("sample_stream.log")
file_handler.setFormatter(formatter)
file_handler.setLevel(logging.ERROR)
# file_handler.setLevel(logging.INFO)

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.DEBUG)
stream_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(stream_handler)


def add(x, y):
    return x + y


def multiple(x, y):
    return x * y


def subtract(x, y):
    return x - y


def divide(x, y):
    return x / y


if __name__ == "__main__":
    logger.debug(f"add 5 6 total: {add(5, 6)}")
    logger.debug(f"multiple 5 6 total: {multiple(5, 6)}")
    logger.debug(f"subtract 5 6 total: {subtract(5, 6)}")
    logger.debug(f"divide 5 6 total: {divide(5, 6)}")

    logger.error(f"add 5 6 total: {add(5, 6)}")
    logger.error(f"multiple 5 6 total: {multiple(5, 6)}")
    logger.error(f"subtract 5 6 total: {subtract(5, 6)}")
    logger.error(f"divide 5 6 total: {divide(5, 6)}")

    logger.info(f"add 5 6 total: {add(5, 6)}")
    logger.info(f"multiple 5 6 total: {multiple(5, 6)}")
    logger.info(f"subtract 5 6 total: {subtract(5, 6)}")
    logger.info(f"divide 5 6 total: {divide(5, 6)}")
