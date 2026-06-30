from src.similarity import SimilarityEngine
from src.models import CandidateProfile


def test_email_similarity():

    engine = SimilarityEngine()

    c1 = CandidateProfile(
        candidate_id="1",
        full_name="John Doe",
        emails=["john@gmail.com"]
    )

    c2 = CandidateProfile(
        candidate_id="2",
        full_name="Jon Doe",
        emails=["john@gmail.com"]
    )

    result = engine.compare(c1, c2)

    assert result.score >= 0.5