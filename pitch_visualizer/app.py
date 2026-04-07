from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .service import run_pitch_visualizer

app = FastAPI(title="The Pitch Visualizer", version="1.0.0")
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")
templates = Jinja2Templates(directory="pitch_visualizer/templates")


@app.get("/")
def health() -> dict:
    return {"message": "Pitch Visualizer is running"}


@app.post("/generate")
def generate(text: str = Form(...), style: str = Form("cinematic")) -> JSONResponse:
    result = run_pitch_visualizer(text=text, style=style, output_dir=Path("outputs/pitch"))
    return JSONResponse(result)


@app.post("/generate/storyboard")
def generate_storyboard(request: Request, text: str = Form(...), style: str = Form("cinematic")):
    result = run_pitch_visualizer(text=text, style=style, output_dir=Path("outputs/pitch"))
    return templates.TemplateResponse("storyboard.html", {"request": request, "panels": result["panels"]})
