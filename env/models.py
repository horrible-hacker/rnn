from typing import List, Literal, Optional
from pydantic import BaseModel, Field
class Observation(BaseModel):
    task_id: str
    difficulty: Literal["easy", "medium", "hard"]
    code_snippet: str
    language: str
    instructions: str
class Issue(BaseModel):
    line: int
    issue_type: str
    severity: Literal["low", "medium", "high", "critical"]
    description: str
    suggestion: Optional[str] = None

class Action(BaseModel):
    issues: List[Issue]
class Reward(BaseModel):
    score: float = Field(ge=0.0, le=1.0)
    breakdown: dict
    feedback: str