import logging


logging.basicConfig(
    filename="simple.log",
    level=logging.DEBUG,
    format="%(asctime)s:%(name)s:%(message)s",
)


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiple(x, y):
    return x * y


def divide(x, y):
    return x / y


if __name__ == "__main__":
    logging.debug(f"add {5} {7}: {add(5, 7)}")
    logging.debug(f"subtract {5} {7}: {subtract(5, 7)}")
    logging.debug(f"multiple {5} {7}: {multiple(5, 7)}")
    logging.debug(f"divide {5} {7}: {divide(5, 7)}")
