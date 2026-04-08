from tasks.task1_bugs import Task1Bugs
from tasks.task2_style import Task2Style
from tasks.task3_security import Task3Security
from typing import Dict, Type

from tasks.task1_bugs import Task1Bugs
from tasks.task2_style import Task2Style
from tasks.task3_security import Task3Security


# Base registry of all tasks
TASK_REGISTRY: Dict[str, Type] = {
    "task1_easy": Task1Bugs,
    "task2_medium": Task2Style,
    "task3_hard": Task3Security,
}


def get_task(task_id: str):
    if task_id not in TASK_REGISTRY:
        raise ValueError(f"Unknown task_id: {task_id}")
    return TASK_REGISTRY[task_id]()