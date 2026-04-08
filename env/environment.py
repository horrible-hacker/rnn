from typing import Any, Dict, Optional, Tuple
from env.models import Observation, Action, Reward
from tasks import get_task


class CodeReviewEnvironment:
    def __init__(self):
        self.current_task = None
        self.current_observation = None
        self.done = False
        self.step_count = 0
    def reset(self, task_id: str) -> Observation:
        self.done = False
        self.step_count = 0
        self.current_task = self._load_task(task_id)
        self.current_observation = self.current_task.get_observation()
        return self.current_observation
    def step(self, action: Action) -> Tuple[Observation, Reward, bool, Dict]:
        self.step_count += 1
        reward = self.current_task.grade(action)
        self.done = True
        info = {"step_count": self.step_count}
        return self.current_observation, reward, self.done, info

    def state(self) -> Dict[str, Any]:
        return {
            "task_id": self.current_task.task_id if self.current_task else None,
            "done": self.done,
            "step_count": self.step_count
        }

    def _load_task(self, task_id: str):
        return get_task(task_id)