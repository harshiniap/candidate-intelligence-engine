"""
Abstract base class for all adapters.
"""

from abc import ABC, abstractmethod
from typing import List
from src.models import CandidateProfile


class BaseAdapter(ABC):

    @abstractmethod
    def extract(self) -> List[CandidateProfile]:
        """
        Extract candidate profiles from a source.
        """
        pass