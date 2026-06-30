"""
CSV Adapter

Reads recruiter.csv and converts every row into
CandidateProfile objects.
"""

import csv
from src.adapters.base_adapter import BaseAdapter
from src.models import CandidateProfile


class CSVAdapter:

    def __init__(self, csv_file):

        self.csv_file = csv_file

    def extract(self):

        candidates = []

        with open(self.csv_file, newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                candidate = CandidateProfile(

                    candidate_id=row["candidate_id"],

                    full_name=row["name"],

                    emails=[row["email"]] if row["email"] else [],

                    phones=[row["phone"]] if row["phone"] else [],

                    headline=row["title"]

                )

                candidates.append(candidate)

        return candidates