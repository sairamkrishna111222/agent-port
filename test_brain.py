from logistics_system.brain import LogisticsBrain
import json

brain = LogisticsBrain()
context = {"test": "data"}
print("Testing Brain...")
try:
    # We'll call the internal method to see raw output if possible, or just the public one
    # But _call_gemini is internal. Let's just call analyze_situation and print the result.
    # To debug, I'll modify brain.py to print the error first.
    pass
except Exception as e:
    print(e)

# Actually, let's just use requests directly here to see the error
import requests
from logistics_system import config

url = config.GEMINI_URL + "?key=" + config.GEMINI_API_KEY
payload = {"contents": [{"parts": [{"text": "Hello"}]}]}
print(f"URL: {url}")
resp = requests.post(url, json=payload)
print(f"Status: {resp.status_code}")
print(f"Response: {resp.text}")
