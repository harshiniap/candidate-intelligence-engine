"""
Candidate Merge Engine

Combines two matching candidate profiles into one canonical profile.
"""

from copy import deepcopy

from src.models import (
    CandidateProfile,
    MergeEvidence,
    MergeResult,
    Provenance,
)


class MergeEngine:

    def merge(
        self,
        candidate1: CandidateProfile,
        candidate2: CandidateProfile,
        similarity_score: float,
        matched_fields: list,
    ) -> MergeResult:

        merged = deepcopy(candidate1)

        # -----------------------------
        # Merge Name
        # -----------------------------
        if (
            candidate2.full_name
            and len(candidate2.full_name) > len(merged.full_name or "")
        ):
            merged.full_name = candidate2.full_name

        # -----------------------------
        # Merge Emails
        # -----------------------------
        merged.emails = list(
            dict.fromkeys(
                merged.emails + candidate2.emails
            )
        )

        # -----------------------------
        # Merge Phones
        # -----------------------------
        merged.phones = list(
            dict.fromkeys(
                merged.phones + candidate2.phones
            )
        )

        # -----------------------------
        # Merge Skills
        # -----------------------------
        existing = {
            s.name.lower()
            for s in merged.skills
        }

        for skill in candidate2.skills:

            if skill.name.lower() not in existing:

                merged.skills.append(skill)

        # -----------------------------
        # Merge Experience
        # -----------------------------
        existing_exp = {
            (e.company, e.title)
            for e in merged.experience
        }

        for exp in candidate2.experience:

            key = (exp.company, exp.title)

            if key not in existing_exp:

                merged.experience.append(exp)

        # -----------------------------
        # Merge Links
        # -----------------------------
        if (
            not merged.links.linkedin
            and candidate2.links.linkedin
        ):
            merged.links.linkedin = candidate2.links.linkedin

        # -----------------------------
        # Merge Years Experience
        # -----------------------------
        if (
            candidate2.years_experience
            and (
                merged.years_experience is None
                or candidate2.years_experience > merged.years_experience
            )
        ):
            merged.years_experience = candidate2.years_experience

        # -----------------------------
        # Provenance
        # -----------------------------
        merged.provenance.append(
            Provenance(
                field="merged_profile",
                source="CSV + Recruiter Notes",
                method="Weighted Similarity Merge",
            )
        )

        merged.overall_confidence = similarity_score

        evidence = MergeEvidence(
            candidate1_id=candidate1.candidate_id,
            candidate2_id=candidate2.candidate_id,
            matched_fields=matched_fields,
            confidence_score=similarity_score,
            reason="Profiles merged using weighted similarity.",
        )

        return MergeResult(
            merged_candidate=merged,
            evidence=evidence,
            confidence=similarity_score,
        )