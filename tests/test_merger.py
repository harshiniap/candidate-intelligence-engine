from src.merger import MergeEngine
from src.models import CandidateProfile


def test_merge_name():

    merger = MergeEngine()

    c1 = CandidateProfile(
        candidate_id="1",
        full_name="John Doe"
    )

    c2 = CandidateProfile(
        candidate_id="2",
        full_name="Johnathan Doe"
    )

    result = merger.merge(
        c1,
        c2,
        0.90,
        ["name"]
    )

    assert result.merged_candidate.full_name is not None