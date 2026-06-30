"""
Projection Engine

Projects CandidateProfile objects into runtime configurable
output schemas defined in JSON configuration files.
"""

import json


class ProjectionEngine:

    def __init__(self, config_path):

        with open(config_path, "r", encoding="utf-8") as file:
            self.mapping = json.load(file)

    # ------------------------------------------------------

    def project(self, candidate):

        output = {}

        for output_field, source_field in self.mapping.items():

            value = self._get_nested_value(candidate, source_field)

            # ------------------------------
            # Skills
            # ------------------------------
            if source_field == "skills":

                value = [
                    skill.name
                    for skill in value
                ]

            # ------------------------------
            # Emails
            # ------------------------------
            elif source_field == "emails":

                value = value[0] if value else None

            # ------------------------------
            # Phones
            # ------------------------------
            elif source_field == "phones":

                value = value[0] if value else None

            output[output_field] = value

        return output

    # ------------------------------------------------------

    def _get_nested_value(self, obj, path):

        value = obj

        for part in path.split("."):

            value = getattr(value, part)

        return value