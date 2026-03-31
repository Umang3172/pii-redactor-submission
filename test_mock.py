import urllib.request
import json
import os
import sys

api_key = os.environ.get("GEMINI_API_KEY", "")
if not api_key:
    print("API Key missing.")
    sys.exit(1)
    
text = "Customer Jane Doe (janedoe123@gmail.com) called on Tuesday. Her credit card is stored on file, and her phone number is 555-123-4567. She wants a refund for the blender sent to 123 Main St, Springfield, IL 62701."

print("==================================================")
print("              PII REDACTOR AGENT                  ")
print("==================================================")
print(f"\n[INPUT]\n{text}")

data = {
    "contents": [{"parts":[{"text": "Redact all PII from this text with [REDACTED]. Output only the redacted text:\n" + text}]}]
}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}",
    data=json.dumps(data).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode())
        redacted = result['candidates'][0]['content']['parts'][0]['text'].strip()
        print(f"\n[OUTPUT]\n{redacted}\n")
        print("==================================================")
except Exception as e:
    print(f"\nError connecting to Gemini Model: {e}")
