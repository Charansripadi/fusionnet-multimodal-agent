from __future__ import annotations

from typing import Any, Dict

from .base import Agent


class VisionAgent(Agent):
    """Stub vision agent.

    Replace the logic here with calls to a real vision model or API that
    takes video frames and returns scene, object, or action predictions.
    """

    def __init__(self) -> None:
        super().__init__(name="vision")

    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Running stub vision analysis.")

        frames = payload.get("frames", [])
        payload["vision_summary"] = {
            "num_frames": len(frames),
            "dominant_scene": "indoor stage",
            "actions": ["speaking", "gesturing"],
        }

        return payload
