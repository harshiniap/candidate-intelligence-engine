"""
Projection Engine

Converts CandidateProfile objects into runtime configurable JSON.
"""

import json


class ProjectionEngine:

    def __init__(self, config_path):

        with open(config_path, "r", encoding="utf-8") as file:
            self.mapping = json.load(file)

    def project(self, candidate):

        output = {}

        for output_field, source_field in self.mapping.items():

            value = self._get_nested_value(candidate, source_field)

            if source_field == "skills":

                value = [skill.name for skill in value]

            output[output_field] = value

        return output

    def _get_nested_value(self, obj, path):

        parts = path.split(".")

        value = obj

        for part in parts:

            value = getattr(value, part)

        return value