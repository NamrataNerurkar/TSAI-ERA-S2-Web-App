from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Tokeniser Web App")

# CORS for local dev convenience
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


TEXTBLOCKS = {
    "textblock1": {
        "label": "Simple, clean sentence: \
            <em>Tokenization is the process of splitting text into smaller units called tokens.</em>",
        "text": "Tokenization is the process of splitting text into smaller units called tokens.",
    },
    "textblock2": {
        "label": "With punctuation & contractions: \
            <em>Don’t you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!</em>",
        "text": "Don’t you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!",
    },
    "textblock3": {
        "label": "With emojis, numbers, symbols and extra spaces: \
            <em>In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces.</em>",
        "text": "In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces.",
    },
}


def count_tokens_simple(text: str) -> int:
    if not text:
        return 0
    # Split by whitespace (treat multiple spaces as one separator)
    return len([t for t in text.split() if t])


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    # Simple HTML front end with two boxes: radio selection and file upload
    return """
<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>Tokeniser Web App</title>
  <style>
    body { font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; margin: 24px; }
    .container { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
    .box { border: 1px solid #ddd; border-radius: 8px; padding: 16px; }
    .title { font-weight: 600; margin-bottom: 8px; }
    .result { margin-top: 12px; font-weight: 600; }
    button { padding: 8px 12px; border: 1px solid #ccc; border-radius: 6px; background: #f7f7f7; cursor: pointer; }
    button:hover { background: #efefef; }
    .row { margin: 8px 0; }
    .radio-label { margin-left: 6px; }
  </style>
  </head>
  <body>
    <h1>Tokeniser</h1>
    <div class=\"container\">
      <div class=\"box\"> 
        <div class=\"title\">Choose a text block</div>
        <form id=\"textblock-form\">
          <div id=\"textblock-options\"></div>
          <button type=\"submit\">Count tokens</button>
        </form>
        <div id=\"textblock-result\" class=\"result\"></div>
      </div>
      <div class=\"box\">
        <div class=\"title\">Upload a text file</div>
        <form id=\"upload-form\">
          <input type=\"file\" id=\"file-input\" accept=\".txt,.md,.csv,.json,.log,.py,.js,.ts\" />
          <button type=\"submit\">Count tokens</button>
        </form>
        <div id=\"upload-result\" class=\"result\"></div>
      </div>
    </div>

    <script>
      const textblockForm = document.getElementById('textblock-form');
      const textblockOptions = document.getElementById('textblock-options');
      const textblockResult = document.getElementById('textblock-result');

      async function loadTextblocks() {
        try {
          const res = await fetch('/textblocks');
          const data = await res.json();
          textblockOptions.innerHTML = '';
          for (const tb of data) {
            const row = document.createElement('div');
            row.className = 'row';
            const id = `tb_${tb.key}`;
            row.innerHTML = `<input type=\"radio\" id=\"${id}\" name=\"textblock\" value=\"${tb.key}\" />` +
                            `<label class=\"radio-label\" for=\"${id}\">${tb.label}</label>`;
            textblockOptions.appendChild(row);
          }
        } catch (err) {
          textblockOptions.textContent = 'Failed to load options.';
        }
      }
      loadTextblocks();
      textblockForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const selected = new FormData(textblockForm).get('textblock');
        if (!selected) { textblockResult.textContent = 'Please select a text block.'; return; }
        try {
          const res = await fetch(`/count_textblock?key=${encodeURIComponent(selected)}`);
          const data = await res.json();
          textblockResult.textContent = `Tokens: ${data.count}`;
        } catch (err) {
          textblockResult.textContent = 'Error counting tokens.';
        }
      });

      const uploadForm = document.getElementById('upload-form');
      const uploadResult = document.getElementById('upload-result');
      uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const fileInput = document.getElementById('file-input');
        const file = fileInput.files[0];
        if (!file) { uploadResult.textContent = 'Please choose a file.'; return; }
        const form = new FormData();
        form.append('file', file);
        try {
          const res = await fetch('/count_file', { method: 'POST', body: form });
          const data = await res.json();
          if (!res.ok) {
            uploadResult.textContent = data.error || 'Error counting tokens.';
            return;
          }
          uploadResult.textContent = `Tokens: ${data.count}`;
        } catch (err) {
          uploadResult.textContent = 'Error counting tokens.';
        }
      });
    </script>
  </body>
</html>
    """


@app.get("/count_textblock")
def count_textblock(key: str):
    block = TEXTBLOCKS.get(key)
    if not block:
        return JSONResponse(status_code=404, content={"error": "Unknown textblock"})
    count = count_tokens_simple(block["text"])
    return {"key": key, "label": block["label"], "count": count}


@app.post("/count_file")
async def count_file(file: UploadFile = File(...)):
    try:
        content_bytes = await file.read()
    except Exception:
        return JSONResponse(status_code=400, content={"error": "Failed to read uploaded file."})

    if not content_bytes:
        return JSONResponse(status_code=400, content={"error": "Uploaded file is empty."})

    text = None
    for encoding in ("utf-8", "utf-16", "latin-1"):
        try:
            text = content_bytes.decode(encoding)
            break
        except Exception:
            continue
    if text is None:
        # Fallback using 'utf-8' with replacement characters
        try:
            text = content_bytes.decode("utf-8", errors="replace")
        except Exception:
            return JSONResponse(status_code=415, content={"error": "Unsupported file encoding."})

    count = count_tokens_simple(text)
    return {"filename": file.filename, "count": count}


@app.get("/textblocks")
def get_textblocks():
    return [{"key": key, "label": val["label"]} for key, val in TEXTBLOCKS.items()]


# For running via `python main.py` if desired
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
