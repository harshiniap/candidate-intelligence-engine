"""
Notes Adapter

Reads recruiter notes and converts them into CandidateProfile objects.
"""

import re

from src.adapters.base_adapter import BaseAdapter
from src.models import CandidateProfile, Location, Links, Skill


class NotesAdapter(BaseAdapter):

    def __init__(self, notes_file: str):
        self.notes_file = notes_file

    def extract(self):

        with open(self.notes_file, "r", encoding="utf-8") as file:
            text = file.read()

        sections = text.split("----------------------------------------")

        candidates = []

        for section in sections:

            section = section.strip()

            if not section:
                continue

            name = self._extract(r"Candidate:\s*(.*)", section)
            email = self._extract(r"Email:\s*(.*)", section)
            phone = self._extract(r"Phone:\s*(.*)", section)
            location_text = self._extract(r"Location:\s*(.*)", section)
            experience = self._extract(r"Experience:\s*(.*)", section)
            linkedin = self._extract(r"LinkedIn:\s*(.*)", section)
            skills_text = self._extract(r"Skills:\s*(.*)", section)

            location = self._parse_location(location_text)

            links = Links(
                linkedin=linkedin if linkedin else None
            )

            skills = []

            if skills_text:
                for skill in skills_text.split(","):
                    skills.append(
                        Skill(
                            name=skill.strip(),
                            confidence=0.80,
                            sources=["Recruiter Notes"]
                        )
                    )

            years = None

            if experience:
                match = re.search(r"\d+", experience)
                if match:
                    years = float(match.group())

            candidate = CandidateProfile(
                candidate_id="",
                full_name=name,
                emails=[email] if email else [],
                phones=[phone] if phone else [],
                location=location,
                links=links,
                years_experience=years,
                skills=skills
            )

            candidates.append(candidate)

        return candidates

    def _extract(self, pattern, text):

        match = re.search(pattern, text)

        if match:
            return match.group(1).strip()

        return None

    def _parse_location(self, location):

        if not location:
            return Location()

        parts = [x.strip() for x in location.split(",")]

        city = parts[0] if len(parts) > 0 else None
        region = parts[1] if len(parts) > 1 else None
        country = parts[2] if len(parts) > 2 else None

        return Location(
            city=city,
            region=region,
            country=country
        )