"""
Configuration Loader

Loads project configuration from config.json.
"""

import json


class ConfigLoader:

    def __init__(self,
                 config_path="config/config.json"):

        with open(
                config_path,
                "r",
                encoding="utf-8"
        ) as file:

            self.config = json.load(file)

    def get(self, *keys):

        value = self.config

        for key in keys:

            value = value[key]

        return value