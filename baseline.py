import json
import requests

BASE_URL = "http://localhost:8000"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

TASKS = ["task1_easy", "task2_medium", "task3_hard"]
def run_agent(observation: dict) -> dict:
    prompt = f"""
You are an expert code reviewer.

Here is a {observation['language']} code snippet:

{observation['code_snippet']}

Instructions: {observation['instructions']}

Respond ONLY with a valid JSON object in this exact format, no extra text:
{{
  "issues": [
    {{
      "line": <int>,
      "issue_type": <string>,
      "severity": "low" or "medium" or "high" or "critical",
      "description": <string>,
      "suggestion": <string>
    }}
  ]
}}
"""
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })

    text = response.json()["response"]
    # strip any markdown fences if model adds them
    text = text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(text)