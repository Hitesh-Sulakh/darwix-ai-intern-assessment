from __future__ import annotations

from fastapi import FastAPI

from empathy_engine.app import app as empathy_app
from pitch_visualizer.app import app as pitch_app

app = FastAPI(title="Darwix AI Internship Assignment", version="1.0.0")
app.mount("/empathy", empathy_app)
app.mount("/pitch", pitch_app)


@app.get("/")
def root() -> dict:
    return {
        "message": "Assignment services are live",
        "endpoints": {
            "empathy_health": "/empathy/",
            "empathy_synthesize": "/empathy/synthesize",
            "pitch_health": "/pitch/",
            "pitch_generate": "/pitch/generate",
            "pitch_storyboard": "/pitch/generate/storyboard",
        },
    }
