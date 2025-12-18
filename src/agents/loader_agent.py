from __future__ import annotations

from typing import Any, Dict

from .base import Agent


class LoaderAgent(Agent):
    """Simulates loading multimodal data for a video clip.

    In a real system this would handle reading frames, audio, and metadata
    from disk or an API.
    """

    def __init__(self) -> None:
        super().__init__(name="loader")

    def run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Loading dummy multimodal inputs.")

        payload.setdefault("video_id", "demo-video-001")
        payload.setdefault("frames", ["frame_1", "frame_2", "frame_3"])
        payload.setdefault("audio", "simulated audio track")
        payload.setdefault("transcript", "A person is speaking confidently on stage.")

        return payload
