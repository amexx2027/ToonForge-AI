# ToonForge-AI

ToonForge-AI is a starter workspace for creating short-form animated story videos.

## Current MVP

- FastAPI backend and health endpoint.
- Web interface for character profiles and storyboards.
- SQLite character library with create, list, edit and delete operations.
- Reusable visual consistency prompts for saved characters.
- Assign saved characters to a storyboard; their reference prompts are attached to every scene.
- Five-scene vertical 9:16 storyboard preview.\n- Free community-queue image generation through AI Horde, with job status polling.

**Current limitation:** AI Horde image generation is integrated, but character-reference image conditioning, video generation, audio synthesis and MP4 export are not implemented yet. AI Horde is a community service: availability and queue times depend on volunteer workers. Free access is not a guaranteed service-level agreement.

## AI Horde configuration\n\nThe image generator works with AI Horde's anonymous key by default. If you have an AI Horde account, you can optionally set `AI_HORDE_API_KEY` as an environment variable to use your own key. Never commit your key to GitHub.\n\n## Run locally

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
- `POST /api/storyboard` (optional `character_ids` list)\n- `POST /api/images` (submit an AI Horde image job)\n- `GET /api/images/{job_id}` (check job status and retrieve completed image data)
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
