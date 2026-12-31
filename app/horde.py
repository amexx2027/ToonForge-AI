"""Minimal AI Horde client using Python's standard library."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = "https://aihorde.net/api/v2"
API_KEY = os.getenv("AI_HORDE_API_KEY", "0000000000")


class HordeError(Exception):
    pass


def _request(path: str, method: str = "GET", payload: dict | None = None):
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = Request(
        BASE_URL + path,
        data=body,
        method=method,
        headers={
            "apikey": API_KEY,
            "Client-Agent": "ToonForge-AI:0.1:github.com/amexx2027/ToonForge-AI",
            "Content-Type": "application/json",
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise HordeError(f"AI Horde returned HTTP {exc.code}: {detail[:500]}") from exc
    except (URLError, TimeoutError) as exc:
        raise HordeError(f"Could not reach AI Horde: {exc}") from exc


def start_generation(prompt: str, width: int = 512, height: int = 512):
    payload = {
        "prompt": prompt,
        "params": {
            "width": width,
            "height": height,
            "steps": 20,
            "n": 1,
            "cfg_scale": 7,
            "sampler_name": "k_euler_a",
            "post_processing": [],
        },
        "nsfw": False,
        "censor_nsfw": True,
        "trusted_workers": False,
        "slow_workers": True,
        "r2": True,
    }
    return _request("/generate/async", "POST", payload)


def generation_status(job_id: str):
    return _request(f"/generate/status/{job_id}")
