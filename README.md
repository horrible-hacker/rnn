---
title: Code Review OpenEnv
emoji: 🔍
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
tags:
  - openenv
  - code-review
  - security
license: m

# Code Review OpenEnv

An OpenEnv-compliant environment that simulates real-world code review.
An AI agent reads code snippets and must detect bugs, style issues,
and security vulnerabilities — scored by deterministic graders.

## Why This Exists
Code review is one of the most common and high-value tasks senior engineers do.
This environment lets you train and evaluate agents on exactly that —
with clear, reproducible scoring.
## Tasks

| Task | Difficulty | Description | Max Score |
|------|------------|-------------|-----------|
| task1_easy | Easy | Detect an off-by-one bug in a short function | 1.0 |
| task2_medium | Medium | Audit a function for bugs, style issues, bad practices | 1.0 |
| task3_hard | Hard | Find security vulnerabilities in a Flask login route | 1.0 |
## Observation Space
| Field | Type | Description |
|-------|------|-------------|
| task_id | string | Unique task identifier |
| difficulty | string | easy / medium / hard |
| code_snippet | string | The code to review |
| language | string | Programming language |
| instructions | string | What the agent must do |

## Action Space
The agent returns a list of issues, each with:
| Field | Type | Description |
|-------|------|-------------|
| line | int | Line number of the issue |
| issue_type | string | e.g. off_by_one, sql_injection |
| severity | string | low / medium / high / critical |
| description | string | What the issue is |
| suggestion | string | How to fix it |
## Setup & Usage

### Run with Docker
```bash
docker build -t code-review-env .
docker run -p 7860:7860 code-review-env
```

### Run locally
```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 7860
```

### Run baseline
```bash
# Make sure Ollama is running with llama3
ollama pull llama3
python baseline.py
```
## Baseline Scores (llama3 via Ollama)

| Task | Score |
|------|-------|
| task1_easy | 0.75 |
| task2_medium | 0.50 |
| task3_hard | 0.60 |
| **Average** | **0.62** |

> Note: Scores are approximate. Run `baseline.py` to reproduce.