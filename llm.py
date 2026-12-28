import requests

MODEL = "llama3.2:3b"
URL = "http://localhost:11434/api/generate"


def ask_llm(prompt):
    """Send a prompt to the local Ollama model and return its text reply."""
    try:
        res = requests.post(URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
        }, timeout=120)
        res.raise_for_status()
        return res.json()["response"]
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Ollama se jawab nahi aya: {e}")
