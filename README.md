# Tokeniser Web App

Counts tokens in predefined text blocks or in uploaded text files, using a simple space-splitting heuristic. Built with FastAPI and served locally with a minimal HTML+JS UI.

<!-- Badges -->
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116%2B-009485)
![License](https://img.shields.io/badge/License-MIT-green)

## Table of Contents

- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Running the App](#running-the-app)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works-architectureflow)
- [Customization](#customization)
- [Contributing](#contributing)
- [License](#license)
- [Credits / Acknowledgements](#credits--acknowledgements)

## Features

- **Count tokens in textblocks**: Select from 3 curated text blocks and see counts instantly.
- **Count tokens in uploaded files**: Upload a text file; the server counts tokens.
- **Simple frontend UI**: Minimal HTML+JS page served by FastAPI.
- **Robust file decoding**: Tries multiple encodings and falls back gracefully.

## Demo

- Open the app and choose a radio option to see its token count.
- Upload a `.txt`/`.md`/`.json` file to see the token count for the whole file.

## Installation

Requirements:
- Python 3.11+

Option A) Using `uv` (recommended):

```bash
git clone <repo-url>
cd Tokeniser_Web_App
uv sync
```

Option B) Using `venv` + `pip`:

```bash
git clone <repo-url>
cd Tokeniser_Web_App
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
pip install fastapi uvicorn python-multipart
```

## Running the App

Option A) `uv`:

```bash
uv run python main.py
```

Option B) `uvicorn` directly:

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/` in your browser.

## API Endpoints

- `GET /` → returns the frontend HTML.

- `GET /textblocks` → lists available text blocks.

  Example response:

  ```json
  [
    { "key": "textblock1", "label": "Simple, clean sentence: <em>Tokenization is the process of splitting text into smaller units called tokens.</em>" },
    { "key": "textblock2", "label": "With punctuation & contractions: <em>Don’t you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!</em>" },
    { "key": "textblock3", "label": "With emojis, numbers, symbols and extra spaces: <em>In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces.</em>" }
  ]
  ```

- `GET /count_textblock?key=...` → counts tokens in a selected text block.

  Example request:

  ```http
  GET /count_textblock?key=textblock1
  ```

  Example response:

  ```json
  { "key": "textblock1", "label": "Simple, clean sentence: <em>Tokenization is the process of splitting text into smaller units called tokens.</em>", "count": 13 }
  ```

- `POST /count_file` → counts tokens in an uploaded file.

  Request (multipart form-data):

  - field name: `file`

  Example response:

  ```json
  { "filename": "notes.md", "count": 256 }
  ```

  Error responses:

  ```json
  { "error": "Uploaded file is empty." }
  { "error": "Unsupported file encoding." }
  { "error": "Failed to read uploaded file." }
  ```

## Project Structure

```
.
├── main.py
├── README.md
├── pyproject.toml
├── uv.lock
├── prompts.md
└── testing.json
```

## How It Works (Architecture/Flow)

- The browser loads `/`, which serves a minimal HTML+JS page.
- On load, the page fetches `/textblocks` and renders radio options from server-provided labels.
- When you select a text block and submit, the page calls `/count_textblock?key=...` and displays the count.
- When you upload a file, the page `POST`s it to `/count_file` using multipart form-data and shows the count (or an error message).
- Tokenization: the backend uses a simple whitespace split (`text.split()`) and counts non-empty tokens.

```
Browser (HTML+JS)
   ├─ GET /            → HTML
   ├─ GET /textblocks  → list labels
   ├─ GET /count_textblock?key=... → { count }
   └─ POST /count_file (multipart) → { count }

FastAPI (main.py)
   ├─ TEXTBLOCKS store
   ├─ count_tokens_simple(text)
   └─ robust decoding for uploads (utf-8, utf-16, latin-1, fallback)
```

## Customization

- **Add/Edit textblocks**: Update the `TEXTBLOCKS` dict in `main.py` (keys, labels, and text). The frontend fetches labels dynamically, so changes are reflected without editing HTML.
- **Change tokenization logic**: Modify `count_tokens_simple(text: str)` in `main.py`. For example, to split on punctuation differently, replace the `text.split()` logic with your own approach.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## License

MIT

## Credits / Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)

