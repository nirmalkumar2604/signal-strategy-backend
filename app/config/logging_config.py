# app/config/logging_config.py

import logging
import sys
from logging.config import dictConfig

from app.config.settings import get_settings


def setup_logging() -> None:
    """
    Central logging configuration.
    Equivalent to Java log4j / logback configuration.
    """

    settings = get_settings()

    log_level = settings.LOG_LEVEL.upper()

    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,

        # -------------------------
        # Formatters
        # -------------------------
        "formatters": {
            "default": {
                "format": (
                    "%(asctime)s | "
                    "%(levelname)s | "
                    "%(name)s | "
                    "%(message)s"
                ),
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
            "verbose": {
                "format": (
                    "%(asctime)s | "
                    "%(levelname)s | "
                    "%(name)s | "
                    "%(filename)s:%(lineno)d | "
                    "%(message)s"
                ),
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
        },

        # -------------------------
        # Handlers
        # -------------------------
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": log_level,
                "formatter": "default",
                "stream": sys.stdout,
            },
        },

        # -------------------------
        # Loggers
        # -------------------------
        "loggers": {
            # Root logger
            "": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },

            # Reduce noise from uvicorn
            "uvicorn": {
                "level": "INFO",
            },
            "uvicorn.error": {
                "level": "INFO",
            },
            "uvicorn.access": {
                "level": "WARNING",
            },
        },
    }

    dictConfig(logging_config)