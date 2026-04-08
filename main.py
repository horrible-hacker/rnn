from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from env.environment import CodeReviewEnvironment
from env.models import Action

app = FastAPI(title="Code Review OpenEnv", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

env = CodeReviewEnvironment()
@app.post("/reset/{task_id}")
def reset(task_id: str):
    try:
        obs = env.reset(task_id)
        return obs.model_dump()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/step")
def step(action: Action):
    if env.current_task is None:
        raise HTTPException(status_code=400, detail="Call /reset first")
    obs, reward, done, info = env.step(action)
    return {
        "observation": obs.model_dump(),
        "reward": reward.model_dump(),
        "done": done,
        "info": info
    }

@app.get("/state")
def state():
    return env.state()
@app.get("/")
def root():
    return {"status": "ok", "env": "code-review-env"}

@app.get("/tasks")
def list_tasks():
    return {
        "tasks": [
            {"id": "task1_easy",   "difficulty": "easy",   "description": "Bug detection"},
            {"id": "task2_medium", "difficulty": "medium", "description": "Style and bug audit"},
            {"id": "task3_hard",   "difficulty": "hard",   "description": "Security vulnerability review"},
        ]
    }