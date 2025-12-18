from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List

from ..agents.audio_agent import AudioAgent
from ..agents.loader_agent import LoaderAgent
from ..agents.nlp_agent import NLPAagent
from ..agents.vision_agent import VisionAgent


@dataclass
class FusionController:
    """Coordinates the sequence of agents in the FusionNet pipeline."""

    loader: LoaderAgent
    vision: VisionAgent
    audio: AudioAgent
    nlp: NLPAagent

    def run(self, initial_payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = initial_payload or {}

        for agent in self._ordered_agents:
            payload = agent.run(payload)

        return payload

    @property
    def _ordered_agents(self) -> List[Any]:
        return [self.loader, self.vision, self.audio, self.nlp]


def build_default_controller() -> FusionController:
    return FusionController(
        loader=LoaderAgent(),
        vision=VisionAgent(),
        audio=AudioAgent(),
        nlp=NLPAagent(),
    )
