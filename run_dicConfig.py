import logging.config
import logging
from log_dictconfig import settings

logging.config.dictConfig(settings)

logger = logging.getLogger("my_app.database")
logger.warning("This is warning message")
