from __future__ import annotations

from typing import Any, Dict

from .base import Agent


class NLPAagent(Agent):
    """Language agent that reasons over fused multimodal context.

    This is written as a pure-Python rule-based component so that the
    project is fully runnable without external API keys. You can swap the
    `reason` method with calls to a real LLM later.
    """

    def __init__(self) -> None:
        super().__init__(name="nlp")

    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Synthesizing multimodal insights.")

        vision = payload.get("vision_summary", {})
        audio = payload.get("audio_summary", {})
        transcript = payload.get("transcript", "")

        payload["summary"] = self.reason(vision=vision, audio=audio, transcript=transcript)
        return payload

    def reason(self, vision: Dict[str, Any], audio: Dict[str, Any], transcript: str) -> Dict[str, Any]:
        """Very small, explainable reasoning layer.

        In a real LLM-backed system this would be replaced with prompt
        templates and tool-calling logic.
        """

        scene = vision.get("dominant_scene", "unknown location")
        actions = ", ".join(vision.get("actions", [])) or "unknown actions"
        emotion = audio.get("dominant_emotion", "neutral")
        energy = audio.get("energy_level", "medium")

        narrative = (
            f"The clip takes place in an {scene}. The subject appears to be {actions}. "
            f"The vocal delivery sounds {emotion} with {energy} energy. "
            f"Based on the transcript, the overall tone is professional and confident."
        )

        return {
            "high_level_tags": ["talk", "presentation", emotion],
            "estimated_emotion": emotion,
            "energy": energy,
            "narrative_summary": narrative,
            "supporting_transcript": transcript,
        }
