from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Form
from fastapi.responses import JSONResponse

from .service import run_empathy_engine

app = FastAPI(title="The Empathy Engine", version="1.0.0")


@app.get("/")
def health() -> dict:
    return {"message": "Empathy Engine is running"}


@app.post("/synthesize")
def synthesize(text: str = Form(...)) -> JSONResponse:
    result = run_empathy_engine(text=text, output_dir=Path("outputs/empathy"))
    return JSONResponse(result)
