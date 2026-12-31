"""Starter storyboard generation logic for ToonForge-AI."""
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


def build_storyboard(
    prompt: str,
    style: str = "3D cartoon",
    language: str = "en",
    characters: list[dict] | None = None,
) -> dict:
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

    cast = characters or []
    character_refs = [
        {
            "id": character["id"],
            "name": character["name"],
            "visual_prompt": character["visual_prompt"],
        }
        for character in cast
    ]
    scene_output = []
    for scene in scenes:
        scene_data = scene.__dict__.copy()
        scene_data["characters"] = character_refs
        if character_refs:
            names = ", ".join(item["name"] for item in character_refs)
            scene_data["visual"] += (
                f" Feature these saved characters: {names}. "
                "Preserve each assigned character's exact reference design and do not blend their features."
            )
        scene_output.append(scene_data)

    return {
        "title": clean_prompt[:72],
        "style": style,
        "language": language,
        "format": "9:16",
        "total_duration_seconds": sum(scene.duration_seconds for scene in scenes),
        "status": "storyboard_preview",
        "characters": character_refs,
        "scenes": scene_output,
        "note": "This is a storyboard preview with saved character references attached. Video rendering and voice generation are not connected yet.",
    }
