
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def groq_summarize(context: str, model="llama3-8b-8192", max_words=80):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Set GROQ_API_KEY in .env")

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a professional summarizer."},
            {"role": "user", "content": f"Summarize this document in 1-2 sentences under {max_words} words:\n\n{context}"}
        ],
        "max_tokens": 200,
        "temperature": 0.3
    }

    resp = requests.post(url, headers=headers, json=payload)
    resp.raise_for_status()
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()
