"""FastAPI entry point for the ToonForge-AI MVP."""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.story import build_storyboard

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title="ToonForge-AI", version="0.1.0", description="A starter workspace for short-form animated stories.")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


class StoryRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=500)
    style: str = Field(default="3D cartoon", max_length=80)
    language: str = Field(default="en", max_length=8)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"ok": True, "app": "ToonForge-AI", "version": "0.1.0"}


@app.post("/api/storyboard")
def storyboard(request: StoryRequest):
    try:
        return build_storyboard(request.prompt, request.style, request.language)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
