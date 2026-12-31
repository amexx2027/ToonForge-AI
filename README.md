# ToonForge-AI

ToonForge-AI is a local-first toolkit for making short-form motion-comic videos on a phone or computer.

## Current features

- FastAPI backend and health endpoint.
- SQLite character library with create, list, edit and delete operations.
- Reusable visual consistency prompts for saved characters.
- Five-scene vertical 9:16 storyboard preview.
- Browser-based motion-comic renderer: choose local images, add camera zoom/pan movement, scene titles and narration captions, then export a WebM video.
- The motion-comic renderer runs client-side. Selected images are not uploaded by the renderer.

## Local setup

Requires Python 3.10+.

```bash
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open `http://127.0.0.1:8000` on the same device. On Android, a local Python environment such as Termux can run the backend; use the phone browser to open the local address. If opening from another device on the same Wi-Fi, use the phone's local network IP address.

## API

- `GET /api/health`
- `POST /api/storyboard`
- `GET /api/characters`
- `POST /api/characters`
- `GET /api/characters/{character_id}`
- `PUT /api/characters/{character_id}`
- `DELETE /api/characters/{character_id}`

## Important limitations

- No external image or video generation API is called.
- The first renderer animates images selected from local device storage. It does not synthesize new anime artwork or full character animation.
- Export is WebM, depending on browser MediaRecorder support. MP4 conversion and audio tracks are not included yet.
- Storyboard text is template-based and generated locally by the app.
