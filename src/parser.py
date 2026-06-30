"""
parser.py

Responsible for reading candidate profiles
from a JSON file.
"""

import json
from pathlib import Path

from src.exceptions import ParsingError


class CandidateParser:
    """
    Reads candidate profiles from a JSON file.
    """

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def parse(self):
        """
        Reads and returns candidate profiles.

        Returns:
            list

        Raises:
            ParsingError
        """

        if not self.file_path.exists():
            raise ParsingError(
                f"Input file not found: {self.file_path}"
            )

        try:

            with open(
                self.file_path,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            if not isinstance(data, list):
                raise ParsingError(
                    "Input JSON should contain a list of profiles."
                )

            return data

        except json.JSONDecodeError as e:
            raise ParsingError(
                f"Invalid JSON: {e}"
            )