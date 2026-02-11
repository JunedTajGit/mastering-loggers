import logging.config

settings = {
    "version": 1,
    "formatters": {
        "default": {
            "format": "%(asctime)s:%(name)s:%(levelname)s:%(message)s",
        }
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "default"},
        "file": {
            "class": "logging.FileHandler",
            "filename": "app.log",
            "formatter": "default",
        },
    },
    "loggers": {
        "my-app": {"level": "WARNING", "handlers": ["file"], "propagate": False},
        "my-app.database": {
            "level": "WARNING",
            "handlers": ["console"],
        },
    },
}
