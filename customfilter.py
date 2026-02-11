import logging

logger = logging.getLogger(__name__)
stream_handler = logging.StreamHandler()

logger.addHandler(stream_handler)
logger.setLevel(logging.INFO)


# this function filter implement at last and further filter output of custom class filter.
def custom_filter(record: logging.LogRecord):
    return "oops" in record.getMessage()


logger.addFilter(custom_filter)


# if using only the below class as filter then it will filter two messages
class customFilter(logging.Filter):
    def filter(self, record: logging.LogRecord):
        return record.levelno >= logging.WARNING


logger.addFilter(customFilter())

logger.info("This is an info message")
logger.warning("This is a warning message")
logger.warning("This is an oops message")
