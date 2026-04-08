from env.models import Observation, Action, Reward

MESSY_CODE = """
def ProcessUserData(userData):
    x = []
    for i in range(0, len(userData)):
        if userData[i]['age'] > 18:
            x.append(userData[i])
    passwd = "admin123"
    return x
"""
class Task2Style:
    task_id = "task2_medium"

    def get_observation(self) -> Observation:
        return Observation(
            task_id=self.task_id,
            difficulty="medium",
            code_snippet=MESSY_CODE,
            language="python",
            instructions="Find all bugs, style issues, and bad practices. Report each with line number, issue_type, severity, and description."
        )
    def grade(self, action: Action) -> Reward:
        # ground truth issues
        expected = {
            "naming_convention": 2,    # line 2: function name not snake_case
            "unused_variable": 3,      # line 3: x is vague
            "hardcoded_secret": 7,     # line 7: passwd hardcoded
            "missing_docstring": 2,    # line 2: no docstring
        }

        found = set()
        false_positives = 0

        for issue in action.issues:
            if issue.issue_type in expected:
                found.add(issue.issue_type)
            else:
                false_positives += 1

        recall = len(found) / len(expected)
        precision_penalty = min(false_positives * 0.1, 0.3)
        score = max(0.0, round(recall - precision_penalty, 2))

        return Reward(
            score=score,
            breakdown={
                "found": list(found),
                "missed": list(set(expected.keys()) - found),
                "false_positives": false_positives
            },
            feedback=f"Caught {len(found)}/{len(expected)} issues. False positives: {false_positives}"
        )