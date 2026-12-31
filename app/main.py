"""FastAPI entry point for the ToonForge-AI MVP."""
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.characters import create_character, delete_character, get_character, list_characters, update_character
from app.story import build_storyboard
from app.horde import HordeError, generation_status, start_generation


ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title="ToonForge-AI", version="0.3.0", description="A starter workspace for short-form animated stories.")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


class StoryRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=500)
    style: str = Field(default="3D cartoon", max_length=80)
    language: str = Field(default="en", max_length=8)
    character_ids: list[str] = Field(default_factory=list, max_length=20)


class CharacterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    age: str = Field(default="", max_length=40)
    species: str = Field(default="Human", max_length=80)
    appearance: str = Field(min_length=5, max_length=1000)
    outfit: str = Field(default="", max_length=500)
    personality: str = Field(default="", max_length=500)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"ok": True, "app": "ToonForge-AI", "version": "0.3.0"}


@app.post("/api/storyboard")
def storyboard(request: StoryRequest):
    selected = []
    for character_id in request.character_ids:
        character = get_character(character_id)
        if not character:
            raise HTTPException(status_code=404, detail=f"Character not found: {character_id}")
        selected.append(character)
    try:
        return build_storyboard(request.prompt, request.style, request.language, selected)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/characters")
def characters():
    return {"characters": list_characters()}


@app.post("/api/characters", status_code=201)
def add_character(request: CharacterRequest):
    return create_character(request.model_dump())


@app.get("/api/characters/{character_id}")
def character_detail(character_id: str):
    character = get_character(character_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found.")
    return character


@app.put("/api/characters/{character_id}")
def edit_character(character_id: str, request: CharacterRequest):
    character = update_character(character_id, request.model_dump())
    if not character:
        raise HTTPException(status_code=404, detail="Character not found.")
    return character


@app.delete("/api/characters/{character_id}", status_code=204)
def remove_character(character_id: str):
    if not delete_character(character_id):
        raise HTTPException(status_code=404, detail="Character not found.")
    return Response(status_code=204)



class ImageRequest(BaseModel):
    prompt: str = Field(min_length=5, max_length=1500)
    width: int = Field(default=512, ge=256, le=1024)
    height: int = Field(default=512, ge=256, le=1024)


@app.post("/api/images")
def create_image(request: ImageRequest):
    try:
        result = start_generation(request.prompt, request.width, request.height)
        return {"job_id": result["id"], "message": "Image job queued on AI Horde.", "queue_position": result.get("queue_position")}
    except (HordeError, KeyError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.get("/api/images/{job_id}")
def check_image(job_id: str):
    try:
        result = generation_status(job_id)
        generations = result.get("generations", [])
        images = [
            {"id": item.get("id"), "image": item.get("img"), "seed": item.get("seed")}
            for item in generations if item.get("img")
        ]
        return {
            "done": bool(result.get("done")),
            "faulted": bool(result.get("faulted")),
            "processing": bool(result.get("processing")),
            "queue_position": result.get("queue_position"),
            "wait_time": result.get("wait_time"),
            "images": images,
        }
    except HordeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
