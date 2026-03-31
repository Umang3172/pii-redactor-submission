from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import urllib.request
import json
import os

app = FastAPI()

# Get the API Key from environment where Cloud Run will pass it
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

class RedactRequest(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    try:
        with open("index.html", "r") as f:
            return f.read()
    except Exception as e:
        return "UI File Missing."

@app.post("/api/v1/redact")
async def redact_content(req: RedactRequest):
    # This acts as our privacy agent execution pipeline handling the ingestion securely.
    input_text = req.text
    
    data = {"contents": [{"parts":[{"text": "Redact all PII (names, emails, phones, addresses) from this text with [REDACTED]. Return only the censored text:\n" + input_text}]}]}
    request_obj = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}",
        data=json.dumps(data).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    
    try:
        with urllib.request.urlopen(request_obj) as response:
            result = json.loads(response.read().decode())
            redacted = result['candidates'][0]['content']['parts'][0]['text'].strip()
            return {"redacted_text": redacted}
    except Exception as e:
        return {"redacted_text": f"Error from Agent: {str(e)}"}
