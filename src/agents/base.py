from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class Agent(ABC):
    """Base class for all agents in the FusionNet pipeline."""

    name: str

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Process the incoming payload and return an updated payload."""
        raise NotImplementedError

    def log(self, message: str) -> None:
        print(f"[{self.name}] {message}")
