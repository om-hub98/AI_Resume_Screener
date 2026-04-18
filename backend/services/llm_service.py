import requests
import os

OLLAMA_URL = os.getenv("OLLAMA_URL")

def call_llm(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": "qwen3:4b",
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]