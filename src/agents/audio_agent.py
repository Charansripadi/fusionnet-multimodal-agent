from __future__ import annotations

from typing import Any, Dict

from .base import Agent


class AudioAgent(Agent):
    """Stub audio agent.

    In a production system this would compute features such as prosody,
    pitch, and energy, and possibly use a model for emotion recognition.
    """

    def __init__(self) -> None:
        super().__init__(name="audio")

    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Running stub audio analysis.")

        transcript = payload.get("transcript", "")
        payload["audio_summary"] = {
            "dominant_emotion": "confident",
            "energy_level": "high",
            "speech_style": "formal",
            "transcript_excerpt": transcript[:80],
        }

        return payload
