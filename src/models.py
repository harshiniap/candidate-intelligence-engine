"""
Canonical data models for the Multi-Source Candidate Intelligence Engine.

This module defines the canonical schema used internally by the application.
Every input source (CSV, recruiter notes, future resume parser, etc.)
is converted into these models.
"""

from dataclasses import dataclass, field
from typing import List, Optional


# ==========================================================
# Location Model
# ==========================================================

@dataclass
class Location:
    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None


# ==========================================================
# Links Model
# ==========================================================

@dataclass
class Links:
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    other: List[str] = field(default_factory=list)


# ==========================================================
# Skill Model
# ==========================================================

@dataclass
class Skill:
    name: str
    confidence: float = 1.0
    sources: List[str] = field(default_factory=list)


# ==========================================================
# Experience Model
# ==========================================================

@dataclass
class Experience:
    company: str
    title: str
    start: Optional[str] = None
    end: Optional[str] = None
    summary: Optional[str] = None


# ==========================================================
# Education Model
# ==========================================================

@dataclass
class Education:
    institution: str
    degree: Optional[str] = None
    field: Optional[str] = None
    end_year: Optional[int] = None


# ==========================================================
# Provenance Model
# ==========================================================

@dataclass
class Provenance:
    field: str
    source: str
    method: str


# ==========================================================
# Canonical Candidate Profile
# ==========================================================

@dataclass
class CandidateProfile:
    candidate_id: str

    full_name: Optional[str] = None

    emails: List[str] = field(default_factory=list)

    phones: List[str] = field(default_factory=list)

    location: Location = field(default_factory=Location)

    links: Links = field(default_factory=Links)

    headline: Optional[str] = None

    years_experience: Optional[float] = None

    skills: List[Skill] = field(default_factory=list)

    experience: List[Experience] = field(default_factory=list)

    education: List[Education] = field(default_factory=list)

    provenance: List[Provenance] = field(default_factory=list)

    overall_confidence: float = 0.0


# ==========================================================
# Validation Result
# ==========================================================

@dataclass
class ValidationResult:
    """
    Stores validation results for a candidate profile.
    """

    is_valid: bool = True

    errors: List[str] = field(default_factory=list)

    warnings: List[str] = field(default_factory=list)


# ==========================================================
# Merge Evidence (Internal Only)
# ==========================================================

@dataclass
class MergeEvidence:
    """
    Stores why two candidate profiles were merged.

    This is NOT exported in the final JSON.
    It is only used internally for debugging and explainability.
    """

    candidate1_id: str
    candidate2_id: str

    matched_fields: List[str] = field(default_factory=list)

    confidence_score: float = 0.0

    reason: str = ""

    # ==========================================================
# Similarity Result
# ==========================================================

@dataclass
class SimilarityResult:
    """
    Result of comparing two candidate profiles.
    """

    score: float = 0.0

    matched_fields: List[str] = field(default_factory=list)

    reasons: List[str] = field(default_factory=list)

    # ==========================================================
# Merge Result
# ==========================================================

@dataclass
class MergeResult:
    """
    Result of merging two candidate profiles.
    """

    merged_candidate: CandidateProfile

    evidence: MergeEvidence

    confidence: float