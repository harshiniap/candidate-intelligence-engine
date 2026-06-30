"""
Candidate Intelligence Engine

Entry point of the application.

Allows users to provide custom input files
and projection configuration through CLI.
"""

import argparse
import os
import sys

from src.pipeline import CandidatePipeline


def validate_file(path, description):
    """
    Validate whether a file exists.
    """

    if not os.path.exists(path):
        print(f"\nERROR: {description} not found.")
        print(f"File : {path}")
        sys.exit(1)


def main():

    parser = argparse.ArgumentParser(
        description="Candidate Intelligence Engine"
    )

    parser.add_argument(
        "--csv",
        default="data/input/recruiter.csv",
        help="Recruiter CSV file"
    )

    parser.add_argument(
        "--notes",
        default="data/input/recruiter_notes.txt",
        help="Recruiter Notes file"
    )

    parser.add_argument(
        "--config",
        default="config/projection_config.json",
        help="Projection configuration file"
    )

    args = parser.parse_args()

    print("=" * 70)
    print("Candidate Intelligence Engine")
    print("=" * 70)

    print("\nInput Files")

    validate_file(args.csv, "CSV file")
    validate_file(args.notes, "Recruiter Notes")
    validate_file(args.config, "Projection Config")

    print(f"CSV       : {args.csv}")
    print(f"Notes     : {args.notes}")
    print(f"Config    : {args.config}")

    pipeline = CandidatePipeline(
        csv_path=args.csv,
        notes_path=args.notes,
        projection_config=args.config
    )

    pipeline.run()


if __name__ == "__main__":
    main()