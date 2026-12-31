"""SQLite-backed character profiles for visual consistency."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from uuid import uuid4

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "toonforge.db"


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS characters (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            age TEXT NOT NULL DEFAULT '',
            species TEXT NOT NULL DEFAULT 'Human',
            appearance TEXT NOT NULL,
            outfit TEXT NOT NULL DEFAULT '',
            personality TEXT NOT NULL DEFAULT '',
            visual_prompt TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    return connection


def list_characters():
    with _connect() as db:
        rows = db.execute("SELECT * FROM characters ORDER BY updated_at DESC").fetchall()
        return [dict(row) for row in rows]


def get_character(character_id: str):
    with _connect() as db:
        row = db.execute("SELECT * FROM characters WHERE id = ?", (character_id,)).fetchone()
        return dict(row) if row else None


def create_character(data: dict):
    character_id = str(uuid4())
    visual_prompt = build_visual_prompt(data)
    with _connect() as db:
        db.execute(
            """INSERT INTO characters
            (id, name, age, species, appearance, outfit, personality, visual_prompt)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (character_id, data["name"], data.get("age", ""), data.get("species", "Human"),
             data["appearance"], data.get("outfit", ""), data.get("personality", ""), visual_prompt),
        )
    return get_character(character_id)


def update_character(character_id: str, data: dict):
    existing = get_character(character_id)
    if not existing:
        return None
    merged = {key: data.get(key, existing[key]) for key in
              ("name", "age", "species", "appearance", "outfit", "personality")}
    visual_prompt = build_visual_prompt(merged)
    with _connect() as db:
        db.execute(
            """UPDATE characters SET name=?, age=?, species=?, appearance=?, outfit=?,
            personality=?, visual_prompt=?, updated_at=CURRENT_TIMESTAMP WHERE id=?""",
            (merged["name"], merged["age"], merged["species"], merged["appearance"],
             merged["outfit"], merged["personality"], visual_prompt, character_id),
        )
    return get_character(character_id)


def delete_character(character_id: str):
    with _connect() as db:
        cursor = db.execute("DELETE FROM characters WHERE id = ?", (character_id,))
        return cursor.rowcount > 0


def build_visual_prompt(data: dict) -> str:
    parts = [
        f"Character: {data['name']}.",
        f"Age: {data.get('age') or 'not specified'}.",
        f"Species: {data.get('species') or 'Human'}.",
        f"Appearance: {data['appearance']}.",
        f"Outfit: {data.get('outfit') or 'not specified'}.",
        f"Personality: {data.get('personality') or 'not specified'}.",
        "Maintain the exact same face, body proportions, colors, hairstyle, outfit and distinctive features in every scene.",
        "Full-body character reference, neutral standing pose, clean readable silhouette, consistent lighting.",
    ]
    return " ".join(parts)
