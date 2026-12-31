"""BytePlus ModelArk Seedance video generation adapter."""
from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = os.getenv("ARK_BASE_URL", "https://ark.ap-southeast.bytepluses.com/api/v3")
MODEL_ID = os.getenv("SEEDANCE_MODEL", "dreamina-seedance-2-6-261215")


class SeedanceError(RuntimeError):
    pass


def _request(path: str, method: str = "GET", payload: dict | None = None) -> dict:
    api_key = os.getenv("ARK_API_KEY", "").strip()
    if not api_key:
        raise SeedanceError(
            "ARK_API_KEY is missing. Add your BytePlus ModelArk API key as an environment variable and restart ToonForge-AI."
        )
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = Request(
        f"{BASE_URL.rstrip('/')}{path}",
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urlopen(request, timeout=60) as response:
            data = response.read().decode("utf-8")
            return json.loads(data) if data else {}
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1200]
        raise SeedanceError(f"BytePlus API error ({exc.code}): {detail}") from exc
    except (URLError, TimeoutError) as exc:
        raise SeedanceError(f"Could not reach BytePlus ModelArk: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise SeedanceError("BytePlus returned an unreadable response.") from exc


def create_video_task(prompt: str, duration: int, ratio: str, generate_audio: bool) -> dict:
    result = _request(
        "/contents/generations/tasks",
        method="POST",
        payload={
            "model": MODEL_ID,
            "content": [{"type": "text", "text": prompt}],
            "duration": duration,
            "ratio": ratio,
            "generate_audio": generate_audio,
            "watermark": True,
        },
    )
    task_id = result.get("id")
    if not task_id:
        raise SeedanceError(f"BytePlus did not return a task ID: {json.dumps(result)[:1000]}")
    return {"task_id": task_id, "status": result.get("status", "queued"), "model": MODEL_ID}


def get_video_task(task_id: str) -> dict:
    result = _request(f"/contents/generations/tasks/{task_id}")
    content = result.get("content") or {}
    return {
        "task_id": result.get("id", task_id),
        "status": result.get("status", "unknown"),
        "video_url": content.get("video_url"),
        "error": result.get("error") or result.get("message"),
        "duration": result.get("duration"),
        "resolution": result.get("resolution"),
        "ratio": result.get("ratio"),
    }
