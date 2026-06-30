"""
Custom exceptions used throughout the project.
"""


class CandidateEngineError(Exception):
    """Base exception for the application."""
    pass


class ConfigurationError(CandidateEngineError):
    """Raised when configuration is invalid."""
    pass


class ValidationError(CandidateEngineError):
    """Raised when profile validation fails."""
    pass


class InvalidProfileError(CandidateEngineError):
    """Raised when a profile is malformed."""
    pass


class ParsingError(CandidateEngineError):
    """Raised when input parsing fails."""
    pass


class MergeError(CandidateEngineError):
    """Raised when profile merging fails."""
    pass


class ExportError(CandidateEngineError):
    """Raised during export failures."""
    pass