"""
Candidate Normalizer

Standardizes candidate profile fields such as
name, email, phone, location and skills.
"""

import json

from src.models import CandidateProfile
from src.models import Skill


class CandidateNormalizer:

    def __init__(self):

        with open(
            "config/skills_alias.json",
            "r",
            encoding="utf-8"
        ) as file:

            aliases = json.load(file)

        self.skill_mapping = {}

        # Create reverse lookup
        for canonical, alias_list in aliases.items():

            self.skill_mapping[canonical.lower()] = canonical

            for alias in alias_list:

                self.skill_mapping[alias.lower()] = canonical

    # ----------------------------------------------------

    def normalize(self, candidate: CandidateProfile):

        self.normalize_name(candidate)

        self.normalize_email(candidate)

        self.normalize_phone(candidate)

        self.normalize_location(candidate)

        self.normalize_skills(candidate)

        return candidate

    # ----------------------------------------------------

    def normalize_name(self, candidate):

        if candidate.full_name:

            candidate.full_name = " ".join(

                candidate.full_name.split()

            ).title()

    # ----------------------------------------------------

    def normalize_email(self, candidate):

        candidate.emails = [

            email.strip().lower()

            for email in candidate.emails

        ]

    # ----------------------------------------------------

    def normalize_phone(self, candidate):

     phones = []

     for phone in candidate.phones:

         digits = "".join(c for c in phone if c.isdigit())

         # Remove leading country code for Indian numbers
         if len(digits) == 12 and digits.startswith("91"):
             digits = digits[2:]

         # Keep only the last 10 digits
         if len(digits) > 10:
             digits = digits[-10:]

         phones.append(digits)


         phones.append(digits)

     candidate.phones = phones

    # ----------------------------------------------------

    def normalize_location(self, candidate):

        if candidate.location.city:

            candidate.location.city = (

                candidate.location.city

                .strip()

                .title()

            )

        if candidate.location.region:

            candidate.location.region = (

                candidate.location.region

                .strip()

                .title()

            )

        if candidate.location.country:

            candidate.location.country = (

                candidate.location.country

                .strip()

                .title()

            )

    # ----------------------------------------------------

    def normalize_skills(self, candidate):

        normalized = []

        seen = set()

        for skill in candidate.skills:

            canonical = self.skill_mapping.get(

                skill.name.lower(),

                skill.name

            )

            canonical = canonical.title()

            if canonical.lower() not in seen:

                normalized.append(

                    Skill(

                        name=canonical,

                        confidence=skill.confidence,

                        sources=skill.sources

                    )

                )

                seen.add(canonical.lower())

        candidate.skills = normalized