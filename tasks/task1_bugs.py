from env.models import Observation, Action, Reward

BUGGY_CODE = """
def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):  # bug 1: off by one
        total += numbers[i]
    average = total / len(numbers)
    return average
"""
class Task1Bugs:
    task_id = "task1_easy"

    def get_observation(self) -> Observation:
        return Observation(
            task_id=self.task_id,
            difficulty="easy",
            code_snippet=BUGGY_CODE,
            language="python",
            instructions="Find all bugs in this code. For each bug, report the line number, issue type, severity, and a short description."
        )

    def grade(self, action: Action) -> Reward:  # ← indented inside class
        score = 0.0
        feedback = []

        for issue in action.issues:
            if issue.line == 4:
                score += 0.5
                feedback.append("Correct: found off-by-one on line 4")
            if issue.issue_type == "off_by_one":
                score += 0.5
                feedback.append("Correct: issue type identified correctly")

        score = min(score, 1.0)

        return Reward(
            score=score,
            breakdown={"line_correct": score >= 0.5, "type_correct": score == 1.0},
            feedback=" | ".join(feedback) if feedback else "No correct issues found"
        )
