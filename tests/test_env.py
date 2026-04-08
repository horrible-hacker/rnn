import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest

from env.environment import CodeReviewEnvironment
from env.models import Action, Issue


def test_reset():
    env = CodeReviewEnvironment()
    obs = env.reset("task1_easy")

    assert obs.task_id == "task1_easy"
    assert env.done is False
    assert env.step_count == 0


def test_step_returns_valid_output():
    env = CodeReviewEnvironment()
    env.reset("task1_easy")

    action = Action(issues=[])

    obs, reward, done, info = env.step(action)

    assert isinstance(done, bool)
    assert "step_count" in info
    assert 0.0 <= reward.score <= 1.0


def test_task1_correct_answer():
    env = CodeReviewEnvironment()
    env.reset("task1_easy")

    action = Action(
        issues=[
            Issue(
                line=4,
                issue_type="bug",
                severity="high",
                description="Off-by-one error in range loop"
            )
        ]
    )

    _, reward, _, _ = env.step(action)

    assert reward.score > 0.5


def test_invalid_task():
    env = CodeReviewEnvironment()

    with pytest.raises(ValueError):
        env.reset("invalid_task")