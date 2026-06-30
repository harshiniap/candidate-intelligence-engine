from src.validator import CandidateValidator
from src.models import CandidateProfile


def test_valid_candidate():

    validator = CandidateValidator()

    candidate = CandidateProfile(
        candidate_id="1",
        full_name="John Doe",
        emails=["john@gmail.com"]
    )

    result = validator.validate(candidate)

    assert result.is_valid


def test_invalid_candidate():

    validator = CandidateValidator()

    candidate = CandidateProfile(
        candidate_id="2"
    )

    result = validator.validate(candidate)

    assert not result.is_valid