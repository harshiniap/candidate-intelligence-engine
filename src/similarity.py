"""
Intelligent Candidate Similarity Engine

Uses weighted matching and fuzzy comparison.
"""

from difflib import SequenceMatcher

from src.models import CandidateProfile
from src.models import SimilarityResult
from src.config_loader import ConfigLoader


class SimilarityEngine:

    def __init__(self):

        config = ConfigLoader()

        # -----------------------------
        # Similarity Threshold
        # -----------------------------
        self.threshold = config.get(
            "similarity",
            "threshold"
        )

        # -----------------------------
        # Matching Weights
        # -----------------------------
        weights = config.get(
            "similarity",
            "weights"
        )

        self.EMAIL_WEIGHT = weights["email"]
        self.PHONE_WEIGHT = weights["phone"]
        self.NAME_WEIGHT = weights["name"]
        self.SKILL_WEIGHT = weights["skills"]
        self.LOCATION_WEIGHT = weights["location"]

    def compare(
        self,
        candidate1: CandidateProfile,
        candidate2: CandidateProfile
    ) -> SimilarityResult:

        result = SimilarityResult()

        score = 0.0

        # -----------------------------------
        # Email Match
        # -----------------------------------

        if set(candidate1.emails) & set(candidate2.emails):

            score += self.EMAIL_WEIGHT

            result.matched_fields.append("email")

            result.reasons.append("Exact email match")

        # -----------------------------------
        # Phone Match
        # -----------------------------------

        if set(candidate1.phones) & set(candidate2.phones):

            score += self.PHONE_WEIGHT

            result.matched_fields.append("phone")

            result.reasons.append("Exact phone match")

        # -----------------------------------
        # Name Similarity
        # -----------------------------------

        if candidate1.full_name and candidate2.full_name:

            similarity = SequenceMatcher(
                None,
                candidate1.full_name.lower(),
                candidate2.full_name.lower()
            ).ratio()

            if similarity >= 0.85:

                score += self.NAME_WEIGHT

                result.matched_fields.append("name")

                result.reasons.append(
                    f"Name similarity {similarity:.2f}"
                )

        # -----------------------------------
        # Skill Overlap (Jaccard)
        # -----------------------------------

        skills1 = {
            skill.name.lower()
            for skill in candidate1.skills
        }

        skills2 = {
            skill.name.lower()
            for skill in candidate2.skills
        }

        if skills1 and skills2:

            overlap = len(skills1 & skills2)

            union = len(skills1 | skills2)

            jaccard = overlap / union

            if jaccard >= 0.40:

                score += self.SKILL_WEIGHT

                result.matched_fields.append("skills")

                result.reasons.append(
                    f"Skill overlap {jaccard:.2f}"
                )

        # -----------------------------------
        # Location Match
        # -----------------------------------

        if (
            candidate1.location.city
            and candidate2.location.city
            and candidate1.location.city.lower()
            == candidate2.location.city.lower()
        ):

            score += self.LOCATION_WEIGHT

            result.matched_fields.append("location")

            result.reasons.append("Location matched")

        result.score = round(score, 2)

        return result