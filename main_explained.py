# Lines 1-3: Import statements
from fastapi import FastAPI, UploadFile, File, Form          # Core FastAPI classes for web framework, file uploads, and form handling
from fastapi.responses import HTMLResponse, JSONResponse     # Response types for serving HTML and JSON data
from fastapi.middleware.cors import CORSMiddleware           # Middleware to handle Cross-Origin Resource Sharing

# Line 5: Create FastAPI application instance
app = FastAPI(title="Tokeniser Web App")                     # Initialize the web app with a title

# Lines 7-14: Configure CORS middleware
# CORS for local dev convenience
app.add_middleware(                                          # Add middleware to handle cross-origin requests
    CORSMiddleware,                                          # Type of middleware
    allow_origins=["*"],                                     # Allow requests from any origin (development only)
    allow_credentials=True,                                  # Allow credentials in requests
    allow_methods=["*"],                                     # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],                                     # Allow all headers
)

# Lines 17-33: Define the text blocks data structure
TEXTBLOCKS = {                                               # Dictionary containing predefined text samples
    "textblock1": {                                          # First text block with key "textblock1"
        # Display label with HTML formatting
        "label": "Simple, clean sentence: \
            <em>Tokenization is the process of splitting text into smaller units called tokens.</em>",
        "text": "Tokenization is the process of splitting text into smaller units called tokens.",  # Actual text for token counting
    },
    "textblock2": {                                          # Second text block with punctuation
        # Display label with HTML formatting
        "label": "With punctuation & contractions: \
            <em>Don't you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!</em>",
        "text": "Don't you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!",  # Text with punctuation
    },
    "textblock3": {                                          # Third text block with emojis and symbols
        # Display label with HTML formatting
        "label": "With emojis, numbers, symbols and extra spaces: \
            <em>In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces.</em>",
        "text": "In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces.",  # Text with emojis, numbers, symbols
    },
}

# Lines 36-41: Token counting function
def count_tokens_simple(text: str) -> int:                   # Function that takes text string, returns integer count
    if not text:                                             # Check if text is empty or None
        return 0                                             # Return 0 for empty text
    # Split by whitespace (treat multiple spaces as one separator)
    return len([t for t in text.split() if t])              # Split text by whitespace, filter out empty strings, return count

# Lines 44-45: Root endpoint that serves the HTML frontend
@app.get("/", response_class=HTMLResponse)                   # Define GET route for root path, specify HTML response type
def index() -> str:                                          # Function that returns the HTML string
    # Simple HTML front end with two boxes: radio selection and file upload
    return """                                               # Return multi-line HTML string
<!DOCTYPE html>                                              # HTML5 document type declaration
<html lang=\"en\">                                          # HTML root element with English language
<head>                                                       # Document head section
  <meta charset=\"UTF-8\" />                                # Character encoding
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />  # Mobile viewport settings
  <title>Tokeniser Web App</title>                          # Page title
  <style>                                                    # CSS styles section
    body { font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; margin: 24px; }  # Body font and margin
    .container { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }                    # Two-column grid layout
    .box { border: 1px solid #ddd; border-radius: 8px; padding: 16px; }                        # Box styling with border and padding
    .title { font-weight: 600; margin-bottom: 8px; }                                            # Title styling
    .result { margin-top: 12px; font-weight: 600; }                                             # Result text styling
    button { padding: 8px 12px; border: 1px solid #ccc; border-radius: 6px; background: #f7f7f7; cursor: pointer; }  # Button styling
    button:hover { background: #efefef; }                                                       # Button hover effect
    .row { margin: 8px 0; }                                                                      # Row spacing
    .radio-label { margin-left: 6px; }                                                          # Radio label spacing
  </style>
  </head>
  <body>                                                      # Document body
    <h1>Tokeniser</h1>                                       # Main heading
    <div class=\"container\">                                 # Container for the two main sections
      <div class=\"box\">                                     # Left box for text block selection
        <div class=\"title\">Choose a text block</div>        # Box title
        <form id=\"textblock-form\">                          # Form for text block selection
          <div id=\"textblock-options\"></div>                # Container for radio buttons (populated by JavaScript)
          <button type=\"submit\">Count tokens</button>       # Submit button
        </form>
        <div id=\"textblock-result\" class=\"result\"></div>  # Container for displaying results
      </div>
      <div class=\"box\">                                     # Right box for file upload
        <div class=\"title\">Upload a text file</div>         # Box title
        <form id=\"upload-form\">                             # Form for file upload
          <input type=\"file\" id=\"file-input\" accept=\".txt,.md,.csv,.json,.log,.py,.js,.ts\" />  # File input with accepted extensions
          <button type=\"submit\">Count tokens</button>       # Submit button
        </form>
        <div id=\"upload-result\" class=\"result\"></div>     # Container for displaying results
      </div>
    </div>

    <script>                                                  # JavaScript section
      const textblockForm = document.getElementById('textblock-form');        # Get reference to text block form
      const textblockOptions = document.getElementById('textblock-options');  # Get reference to options container
      const textblockResult = document.getElementById('textblock-result');    # Get reference to result container

      async function loadTextblocks() {                       # Function to load text blocks from server
        try {
          const res = await fetch('/textblocks');             # Fetch text blocks from server
          const data = await res.json();                      # Parse JSON response
          textblockOptions.innerHTML = '';                    # Clear existing options
          for (const tb of data) {                            # Loop through each text block
            const row = document.createElement('div');        # Create new row element
            row.className = 'row';                            # Add CSS class
            const id = `tb_${tb.key}`;                        # Generate unique ID for radio button
            row.innerHTML = `<input type=\"radio\" id=\"${id}\" name=\"textblock\" value=\"${tb.key}\" />` +  # Create radio button
                            `<label class=\"radio-label\" for=\"${id}\">${tb.label}</label>`;                # Create label
            textblockOptions.appendChild(row);                # Add row to container
          }
        } catch (err) {                                       # Handle errors
          textblockOptions.textContent = 'Failed to load options.';  # Show error message
        }
      }
      loadTextblocks();                                       # Call function when page loads
      textblockForm.addEventListener('submit', async (e) => { # Add event listener for form submission
        e.preventDefault();                                   # Prevent default form submission
        const selected = new FormData(textblockForm).get('textblock');  # Get selected radio button value
        if (!selected) { textblockResult.textContent = 'Please select a text block.'; return; }  # Validate selection
        try {
          const res = await fetch(`/count_textblock?key=${encodeURIComponent(selected)}`);  # Send request to server
          const data = await res.json();                      # Parse response
          textblockResult.textContent = `Tokens: ${data.count}`;  # Display result
        } catch (err) {                                       # Handle errors
          textblockResult.textContent = 'Error counting tokens.';  # Show error message
        }
      });

      const uploadForm = document.getElementById('upload-form');    # Get reference to upload form
      const uploadResult = document.getElementById('upload-result'); # Get reference to upload result container
      uploadForm.addEventListener('submit', async (e) => {          # Add event listener for upload form
        e.preventDefault();                                         # Prevent default form submission
        const fileInput = document.getElementById('file-input');    # Get file input element
        const file = fileInput.files[0];                           # Get selected file
        if (!file) { uploadResult.textContent = 'Please choose a file.'; return; }  # Validate file selection
        const form = new FormData();                               # Create FormData object
        form.append('file', file);                                 # Add file to form data
        try {
          const res = await fetch('/count_file', { method: 'POST', body: form });  # Send file to server
          const data = await res.json();                           # Parse response
          if (!res.ok) {                                           # Check if request was successful
            uploadResult.textContent = data.error || 'Error counting tokens.';  # Display error message
            return;
          }
          uploadResult.textContent = `Tokens: ${data.count}`;      # Display result
        } catch (err) {                                            # Handle errors
          uploadResult.textContent = 'Error counting tokens.';     # Show error message
        }
      });
    </script>
  </body>
</html>
    """

# Lines 147-152: Endpoint to count tokens in a selected text block
@app.get("/count_textblock")                                 # Define GET route for counting text block tokens
def count_textblock(key: str):                               # Function that takes text block key as parameter
    block = TEXTBLOCKS.get(key)                              # Get text block data from dictionary
    if not block:                                            # Check if text block exists
        return JSONResponse(status_code=404, content={"error": "Unknown textblock"})  # Return 404 error if not found
    count = count_tokens_simple(block["text"])               # Count tokens in the text block
    return {"key": key, "label": block["label"], "count": count}  # Return JSON with key, label, and count

# Lines 155-175: Endpoint to count tokens in uploaded file
@app.post("/count_file")                                     # Define POST route for file upload
async def count_file(file: UploadFile = File(...)):          # Async function that takes uploaded file
    try:
        content_bytes = await file.read()                    # Read file content as bytes
    except Exception:                                         # Handle file reading errors
        return JSONResponse(status_code=400, content={"error": "Failed to read uploaded file."})  # Return error response

    if not content_bytes:                                    # Check if file is empty
        return JSONResponse(status_code=400, content={"error": "Uploaded file is empty."})  # Return error for empty file

    text = None                                              # Initialize text variable
    for encoding in ("utf-8", "utf-16", "latin-1"):          # Try different text encodings
        try:
            text = content_bytes.decode(encoding)            # Attempt to decode with current encoding
            break                                            # Exit loop if successful
        except Exception:                                    # Handle decoding errors
            continue                                         # Try next encoding
    if text is None:                                         # If all encodings failed
        # Fallback using 'utf-8' with replacement characters
        try:
            text = content_bytes.decode("utf-8", errors="replace")  # Use UTF-8 with replacement characters
        except Exception:                                    # Handle final decoding error
            return JSONResponse(status_code=415, content={"error": "Unsupported file encoding."})  # Return unsupported media type error

    count = count_tokens_simple(text)                        # Count tokens in decoded text
    return {"filename": file.filename, "count": count}       # Return filename and token count

# Lines 178-179: Endpoint to get list of available text blocks
@app.get("/textblocks")                                      # Define GET route for listing text blocks
def get_textblocks():                                        # Function that returns text block list
    return [{"key": key, "label": val["label"]} for key, val in TEXTBLOCKS.items()]  # Return list of keys and labels

# Lines 182-185: Server startup code
# For running via `python main.py` if desired
if __name__ == "__main__":                                   # Check if script is run directly
    import uvicorn                                           # Import uvicorn server
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)  # Start server with auto-reload