# ToonForge-AI

ToonForge-AI creates character profiles and storyboards, then sends video prompts to BytePlus ModelArk Seedance.

## Features

- FastAPI backend and SQLite character library.
- Reusable character consistency prompts.
- Five-scene storyboard generation.
- Seedance cloud video generation with selectable duration, aspect ratio and optional synchronized audio.
- Storyboard-to-Seedance prompt handoff.
- API key is read only from the server environment and is never exposed to the browser.

## Setup

Requires Python 3.10+.

```bash
python -m venv .venv
pip install -r requirements.txt
export ARK_API_KEY="YOUR_BYTEPLUS_MODELARK_API_KEY"
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`.

On Android with Termux, set the environment variable in the same Termux session before starting Uvicorn. Do not paste your API key into GitHub or the frontend.

## Seedance configuration

Default model: `dreamina-seedance-2-6-261215`.

Optional environment variables:

- `SEEDANCE_MODEL`: change the model ID if your BytePlus account uses another enabled Seedance model.
- `ARK_BASE_URL`: defaults to `https://ark.ap-southeast.bytepluses.com/api/v3`.

BytePlus ModelArk API access and model activation may require an eligible account and prepaid quota. Video generation is asynchronous. Generated video URLs may expire, so download finished videos promptly.

## API

- `GET /api/health`
- `POST /api/storyboard`
- `POST /api/videos`
- `GET /api/videos/{task_id}`
- `GET /api/characters`
- `POST /api/characters`
- `GET /api/characters/{character_id}`
- `PUT /api/characters/{character_id}`
- `DELETE /api/characters/{character_id}`
