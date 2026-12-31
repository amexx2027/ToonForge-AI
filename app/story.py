"""Starter storyboard generation logic for ToonForge-AI.

This module creates structured storyboards without requiring an external AI API.
It is intentionally a deterministic MVP; model integrations can be added later.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Scene:
    number: int
    title: str
    visual: str
    narration: str
    sound: str
    duration_seconds: int


def build_storyboard(prompt: str, style: str = "3D cartoon", language: str = "en") -> dict:
    prompt = prompt.strip()
    if not prompt:
        raise ValueError("Please enter a story idea.")

    clean_prompt = prompt[:500]
    scenes = [
        Scene(1, "The hook", f"Open on the most surprising moment of: {clean_prompt}. Use a fast push-in and a clear focal subject.", "Something is about to change. And nobody sees it coming.", "Low cinematic hit, then a short riser.", 5),
        Scene(2, "The setup", f"Establish the main character and location for: {clean_prompt}. Keep character design and screen direction consistent.", "At first, everything seems normal.", "Quiet ambient atmosphere.", 7),
        Scene(3, "The turn", "Introduce a visible problem or unexpected discovery. Show the cause before the reaction.", "Then one detail changes everything.", "Rising tension with a sharp impact.", 8),
        Scene(4, "The climax", "Show a readable action sequence with clear cause and effect, stable geography, and purposeful cuts.", "There is only one chance to make it right.", "Fast rhythmic impacts and a cinematic swell.", 10),
        Scene(5, "The cliffhanger", "End on a strong visual reveal. Hold the final frame briefly and cut before the answer is revealed.", "But the real danger has only just begun.", "Sudden drop to silence, followed by one ominous sting.", 5),
    ]
    return {
        "title": clean_prompt[:72],
        "style": style,
        "language": language,
        "format": "9:16",
        "total_duration_seconds": sum(scene.duration_seconds for scene in scenes),
        "status": "storyboard_preview",
        "scenes": [scene.__dict__ for scene in scenes],
        "note": "This is a storyboard preview. Video rendering and voice generation are not connected yet."
    }
