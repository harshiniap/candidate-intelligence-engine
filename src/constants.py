"""
Application-wide constants.

Only values that never change should be placed here.
Configuration values belong in config.json.
"""

APP_NAME = "Candidate Intelligence Engine"
APP_VERSION = "1.0.0"

SUPPORTED_EXPORT_FORMATS = ["json", "csv"]

DEFAULT_ENCODING = "utf-8"

DEFAULT_COUNTRY_CODE = "+91"

SUPPORTED_DATE_FORMATS = [
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
    "%m/%d/%Y"
]