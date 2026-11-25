from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
SCORE_FILE = Path(__file__).resolve().parents[2] / "scores.json"
app = FastAPI(title="Canvas Tetris")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class ScoreSubmission(BaseModel):
    score: int = Field(ge=0, le=2_000_000_000)


def _read_high_score() -> int:
    try:
        data = json.loads(SCORE_FILE.read_text(encoding="utf-8"))
        return max(0, int(data.get("high_score", 0)))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return 0


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/score")
def get_score() -> dict[str, int]:
    return {"high_score": _read_high_score()}


@app.post("/api/score")
def save_score(submission: ScoreSubmission) -> dict[str, int]:
    high_score = max(_read_high_score(), submission.score)
    SCORE_FILE.parent.mkdir(parents=True, exist_ok=True)
    SCORE_FILE.write_text(json.dumps({"high_score": high_score}), encoding="utf-8")
    return {"high_score": high_score}


def main() -> None:
    import uvicorn

    uvicorn.run("tetris:app", host="127.0.0.1", port=8000, reload=False)
