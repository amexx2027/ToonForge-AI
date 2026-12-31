# ToonForge-AI

ToonForge-AI is a starter workspace for creating short-form animated story videos.

## Current MVP

- FastAPI backend and health endpoint.
- Web interface for character profiles and storyboards.
- SQLite character library with create, list, edit and delete operations.
- Reusable visual consistency prompts for saved characters.
- Assign saved characters to a storyboard; their reference prompts are attached to every scene.
- Five-scene vertical 9:16 storyboard preview.

**Important:** this MVP stores character descriptions and attaches text references to scenes. It does not yet generate character images or videos, synthesize audio, or export MP4 files.

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

The SQLite database is created automatically at `data/toonforge.db`.

## API

- `GET /api/health`
- `POST /api/storyboard` (optional `character_ids` list)
- `GET /api/characters`
- `POST /api/characters`
- `GET /api/characters/{character_id}`
- `PUT /api/characters/{character_id}`
- `DELETE /api/characters/{character_id}`

## Roadmap

1. Character image references and consistency tooling.
2. Scene-specific character assignment and timeline editing.
3. Image and video generation provider adapters.
4. Voice-over, sound effects and subtitles.
5. FFmpeg-based MP4 assembly and export.
6. Render settings for 9:16, 16:9, 720p and 1080p.
