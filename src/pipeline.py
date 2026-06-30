"""
Candidate Intelligence Pipeline

Coordinates the complete workflow from
multiple data sources to final output.
"""

from src.exporter import ExportEngine

from src.adapters.csv_adapter import CSVAdapter
from src.adapters.notes_adapter import NotesAdapter

from src.validator import CandidateValidator
from src.normalizer import CandidateNormalizer
from src.similarity import SimilarityEngine
from src.merger import MergeEngine
from src.projector import ProjectionEngine

from src.logger import get_logger

logger = get_logger()


class CandidatePipeline:

    def __init__(
        self,
        csv_path,
        notes_path,
        projection_config
    ):

        self.csv_adapter = CSVAdapter(csv_path)

        self.notes_adapter = NotesAdapter(notes_path)

        self.validator = CandidateValidator()

        self.normalizer = CandidateNormalizer()

        self.similarity = SimilarityEngine()

        self.merger = MergeEngine()

        self.projector = ProjectionEngine(
            projection_config
        )

        self.exporter = ExportEngine()

    def run(self):

        logger.info("Loading candidates...")

        csv_candidates = self.csv_adapter.extract()
        notes_candidates = self.notes_adapter.extract()

        logger.info(
            f"CSV Candidates Loaded : {len(csv_candidates)}"
        )

        logger.info(
            f"Notes Candidates Loaded : {len(notes_candidates)}"
        )

        logger.info("Validating candidates...")

        csv_candidates = self.validate(csv_candidates)
        notes_candidates = self.validate(notes_candidates)

        logger.info(
            f"Valid CSV Candidates : {len(csv_candidates)}"
        )

        logger.info(
            f"Valid Notes Candidates : {len(notes_candidates)}"
        )

        logger.info("Normalizing candidates...")

        csv_candidates = self.normalize(csv_candidates)
        notes_candidates = self.normalize(notes_candidates)

        logger.info("Matching and merging candidates...")

        merged_profiles = self.merge(
            csv_candidates,
            notes_candidates
        )

        logger.info(
            f"Merged Profiles : {len(merged_profiles)}"
        )

        logger.info("Projecting output...")

        projected_profiles = [
            self.projector.project(profile)
            for profile in merged_profiles
        ]

        logger.info("Exporting output...")

        self.exporter.export_json(projected_profiles)
        self.exporter.export_csv(projected_profiles)

        logger.info("Pipeline completed successfully.")

        return projected_profiles

    def validate(self, candidates):

        valid = []

        for candidate in candidates:

            result = self.validator.validate(candidate)

            if result.is_valid:
                valid.append(candidate)
            else:
                logger.warning(
                    f"Validation failed for "
                    f"{candidate.candidate_id}: "
                    f"{result.errors}"
                )

        return valid

    def normalize(self, candidates):

        return [
            self.normalizer.normalize(candidate)
            for candidate in candidates
        ]

    def merge(
        self,
        csv_candidates,
        notes_candidates
    ):

        merged_profiles = []

        used_notes = set()

        threshold = self.similarity.threshold

        for csv_candidate in csv_candidates:

            matched = False

            for index, notes_candidate in enumerate(notes_candidates):

                similarity = self.similarity.compare(
                    csv_candidate,
                    notes_candidate
                )

                if similarity.score >= threshold:

                    merged = self.merger.merge(
                        csv_candidate,
                        notes_candidate,
                        similarity.score,
                        similarity.matched_fields
                    )

                    merged_profiles.append(
                        merged.merged_candidate
                    )

                    used_notes.add(index)

                    matched = True

                    break

            if not matched:

                merged_profiles.append(csv_candidate)

        for index, notes_candidate in enumerate(notes_candidates):

            if index not in used_notes:

                merged_profiles.append(notes_candidate)

        return merged_profiles