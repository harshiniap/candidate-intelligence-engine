"""
Exporter Module

Exports projected candidate profiles to JSON and CSV.
"""

import json
import csv
import os


class ExportEngine:

    def __init__(self,
                 json_output="data/output/merged_profiles.json",
                 csv_output="data/output/merged_profiles.csv"):

        self.json_output = json_output
        self.csv_output = csv_output

        os.makedirs(os.path.dirname(json_output), exist_ok=True)

    # ---------------------------------------------------
    # JSON Export
    # ---------------------------------------------------

    def export_json(self, projected_profiles):

        with open(
            self.json_output,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                projected_profiles,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"\nJSON exported -> {self.json_output}")

    # ---------------------------------------------------
    # CSV Export
    # ---------------------------------------------------

    def export_csv(self, projected_profiles):

        if not projected_profiles:
            return

        fieldnames = list(projected_profiles[0].keys())

        with open(
            self.csv_output,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for candidate in projected_profiles:

                row = {}

                for key, value in candidate.items():

                    if isinstance(value, list):

                        row[key] = ", ".join(
                            map(str, value)
                        )

                    else:

                        row[key] = value

                writer.writerow(row)

        print(f"CSV exported -> {self.csv_output}")

    # ---------------------------------------------------
    # Export Everything
    # ---------------------------------------------------

    def export(self, projected_profiles):

        self.export_json(projected_profiles)

        self.export_csv(projected_profiles)