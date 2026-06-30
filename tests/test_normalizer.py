from src.normalizer import CandidateNormalizer
from src.models import CandidateProfile


def test_name_normalization():

    normalizer = CandidateNormalizer()

    candidate = CandidateProfile(
        candidate_id="1",
        full_name="   JOHN DOE   "
    )

    normalized = normalizer.normalize(candidate)

    assert normalized.full_name == "John Doe"