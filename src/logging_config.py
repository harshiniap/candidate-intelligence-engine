"""
Logging Configuration

Centralized logger for the Candidate Intelligence Engine.
"""

import logging
import os


class Logger:

    _logger = None

    @classmethod
    def get_logger(cls):

        if cls._logger is not None:
            return cls._logger

        os.makedirs("logs", exist_ok=True)

        logger = logging.getLogger("CandidateIntelligenceEngine")
        logger.setLevel(logging.INFO)

        # Avoid duplicate handlers
        if logger.handlers:
            return logger

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            "%Y-%m-%d %H:%M:%S"
        )

        # Console
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # File
        file_handler = logging.FileHandler(
            "logs/pipeline.log",
            mode="w",
            encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        cls._logger = logger

        return logger