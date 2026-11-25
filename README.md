# Canvas Tetris

A responsive single-page Tetris game served by FastAPI. The browser handles the game loop and board state; the backend serves static assets and stores the best score in `scores.json`.

## Run

```bash
cd /home/kilroy/prj/tetris
uv sync
uv run tetris
```

Open http://127.0.0.1:8000. Alternatively, run the ASGI app directly:

```bash
uv run uvicorn tetris:app --host 127.0.0.1 --port 8000
```

## Controls

- Left/right arrows or A/D: move
- Up arrow or X: rotate clockwise; Z: rotate counter-clockwise
- Down arrow: soft drop; Space: hard drop
- C or Shift: hold; P or Escape: pause/resume
- Enter: start/restart

## Checks

```bash
uv run pytest -q
```
