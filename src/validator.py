"""
Candidate Validator

Checks whether a candidate profile
contains the required information.
"""

import re

from src.models import CandidateProfile
from src.models import ValidationResult


class CandidateValidator:

    EMAIL_REGEX = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    def validate(self, candidate: CandidateProfile) -> ValidationResult:

        result = ValidationResult()

        # -----------------------
        # Full Name
        # -----------------------

        if not candidate.full_name:

            result.errors.append(
                "Full name is missing."
            )

        # -----------------------
        # Email
        # -----------------------

        if not candidate.emails:

            result.warnings.append(
                "Email is missing."
            )

        else:

            for email in candidate.emails:

                if not re.match(self.EMAIL_REGEX, email):

                    result.errors.append(
                        f"Invalid email: {email}"
                    )

        # -----------------------
        # Phone
        # -----------------------

        if not candidate.phones:

            result.warnings.append(
                "Phone number is missing."
            )

        # -----------------------
        # Experience
        # -----------------------

        if candidate.years_experience is not None:

            if candidate.years_experience < 0:

                result.errors.append(
                    "Years of experience cannot be negative."
                )

        # -----------------------
        # Skills
        # -----------------------

        if not candidate.skills:

            result.warnings.append(
                "No skills available."
            )

        # -----------------------
        # Final Status
        # -----------------------

        if result.errors:

            result.is_valid = False

        return result