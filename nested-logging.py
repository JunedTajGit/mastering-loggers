import logging
import employee

logging.basicConfig(
    filename="sample.log",
    level=logging.DEBUG,
    format="%(asctime)s:%(name)s:%(message)s",
)

# import employee with comment code of basic config.
# As per observation, basic config(root) is registered that basic config will be effective.
# here employee does have basic config so basic config of this file is effective.
# if basic config of employee is registred fist then employee config will be effective for employee and basic config of this file will be effective.


def add(x, y):
    return x + y


def multiple(x, y):
    return x * y


def subtract(x, y):
    return x - y


def divide(x, y):
    return x / y


if __name__ == "__main__":
    logging.debug(f"add 5 6 total: {add(5, 6)}")
    logging.debug(f"multiple 5 6 total: {multiple(5, 6)}")
    logging.debug(f"subtract 5 6 total: {subtract(5, 6)}")
    logging.debug(f"divide 5 6 total: {divide(5, 6)}")
