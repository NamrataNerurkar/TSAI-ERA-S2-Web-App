# Tokeniser Web App

Simple FastAPI app that counts tokens (space-split) for preset text blocks or uploaded files.

## Run locally

1. Install dependencies

```bash
uv sync
```

2. Start the server

```bash
uv run python main.py
```

Open http://localhost:8000 in your browser.

## Endpoints

- GET `/` – HTML UI
- GET `/count_textblock?key=textblock1|textblock2|textblock3` – returns `{ count }`
- POST `/count_file` – multipart upload field `file`; returns `{ count }`

