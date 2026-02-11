import logging
import json

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

stream_handler = logging.StreamHandler()
stream_formatter = logging.Formatter("%(asctime)s:%(name)s:%(levelname)s:%(message)s")
stream_handler.setFormatter(stream_formatter)
logger.addHandler(stream_handler)
# steam logger will log all the log level types


# create JSON custom formatter
class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps(
            {
                "time": record.asctime,
                "name": record.name,
                "level": record.levelname,
                "message": record.getMessage(),
            }
        )


file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.CRITICAL)
file_handler.setFormatter(JsonFormatter())

logger.addHandler(file_handler)
# file handler will only log of set log level type


logger.info("This is info message")
logger.critical("this is critical message")
