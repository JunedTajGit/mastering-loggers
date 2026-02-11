import logging
import Employeefilehandler

# logging.basicConfig(
#     filename="sample.log",
#     level=logging.DEBUG,
#     format="%(asctime)s:%(name)s:%(message)s",
# )

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s:%(name)s:%(message)s")

file_handler = logging.FileHandler("sample.log")
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

# As employee has it's own handler to handle log in different file
# It is not overwritten root basic config
# each file is generating without any issue.
# if handler is defined, it must be refered by handler name for example logger instead of logging.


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
