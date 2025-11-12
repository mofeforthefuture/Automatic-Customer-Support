import time
import os
import json
import csv
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = os.getenv(
    "OPENROUTER_API_URL", "https://openrouter.ai/api/v1/chat/completions")
MODEL = os.getenv("MODEL", "openai/gpt-4o-mini")
COST_PER_1K = float(os.getenv("COST_PER_1K", "0.00015")
                    )  # adjust based on model pricing


def run_query(question: str):
    start = time.time()

    prompt = open("prompts/main_prompt.txt").read()
    full_prompt = f"{prompt}\n\nUser question: {question}"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        # Optional: Your app URL
        "HTTP-Referer": os.getenv("HTTP_REFERER", ""),
        # Optional: Your app name
        "X-Title": os.getenv("APP_NAME", "Multi-Task Text Utility")
    }

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": full_prompt}],
        "temperature": 0.3,
        "response_format": {"type": "json_object"}
    }

    response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload)
    response.raise_for_status()
    data = response.json()

    latency_ms = (time.time() - start) * 1000

    # Extract token usage if available
    usage = data.get("usage", {})
    prompt_tokens = usage.get("prompt_tokens", 0)
    completion_tokens = usage.get("completion_tokens", 0)
    total_tokens = usage.get("total_tokens", prompt_tokens + completion_tokens)
    cost = (total_tokens / 1000) * COST_PER_1K

    result = json.loads(data["choices"][0]["message"]["content"])

    # Log metrics
    os.makedirs("metrics", exist_ok=True)
    with open("metrics/metrics.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            time.strftime("%Y-%m-%d %H:%M:%S"),
            prompt_tokens, completion_tokens, total_tokens,
            f"{latency_ms:.2f}", f"{cost:.6f}"
        ])

    return result


if __name__ == "__main__":
    q = input("Ask a question: ")
    print(json.dumps(run_query(q), indent=2))
