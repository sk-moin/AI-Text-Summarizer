import requests
import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

MODELS = [
    "mistralai/mistral-7b-instruct",
    "nvidia/nemotron-3-super-120b-a12b:free",
    "qwen/qwen3-coder:free"
]

def summarize_text(text: str):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    for model in MODELS:
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "Return ONLY valid JSON: {\"summary\": \"\", \"key_points\": [], \"sentiment\": \"\"}"
                },
                {"role": "user", "content": text}
            ]
        }

        response = requests.post(url, headers=headers, json=payload)
        result = response.json()

        print(f"Trying model: {model}")
        print(result)

        if "error" not in result:
            return result["choices"][0]["message"]["content"]

    raise Exception("All models failed. Try again later.")