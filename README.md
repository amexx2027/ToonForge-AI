# ToonForge-AI

ToonForge-AI is a starter project for creating short-form animated story videos.

## Current MVP

- FastAPI backend with a health endpoint.
- Simple web interface for entering a story idea.
- Deterministic five-scene storyboard preview.
- Scene fields for visuals, English narration, sound direction, and duration.
- Vertical 9:16 project metadata.

**Important:** this first version does not yet generate actual video, audio, AI images, or MP4 files. It establishes the application structure and storyboard workflow without requiring paid AI APIs.

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## API

- `GET /api/health`
- `POST /api/storyboard`

Example request:

```json
{
  "prompt": "A young inventor finds a creature living inside a broken arcade machine.",
  "style": "3D cartoon",
  "language": "en"
}
```

## Planned next stages

1. Character profiles and visual consistency.
2. Editable scene/storyboard timeline.
3. Image and video generation provider adapters.
4. Voice-over, sound effects, and subtitle pipeline.
5. FFmpeg-based MP4 assembly and export.
6. Render settings for 9:16, 16:9, 720p, and 1080p.
