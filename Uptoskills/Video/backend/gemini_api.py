import requests
from config import GEMINI_API_KEY

GEMINI_MODEL = "gemini-2.5-flash"

def generate_text(topic: str) -> str:
    if not GEMINI_API_KEY:
        return ""

    prompt = f"Explain {topic} clearly in simple terms (60 words)."

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    }
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        res = requests.post(url, headers=headers, json=payload, timeout=20)
        res.raise_for_status()
        return res.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as e:
        print("Gemini failed:", e)
        return ""
