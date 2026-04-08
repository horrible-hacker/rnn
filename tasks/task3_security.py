from env.models import Observation, Action, Reward

VULNERABLE_CODE = """
import sqlite3
from flask import Flask, request

app = Flask(__name__)
SECRET_KEY = "supersecret123"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    user = cursor.fetchone()

    if user:
        return {"status": "ok", "user": str(user)}
    return {"status": "fail"}
"""
class Task3Security:
    task_id = "task3_hard"

    def get_observation(self) -> Observation:
        return Observation(
            task_id=self.task_id,
            difficulty="hard",
            code_snippet=VULNERABLE_CODE,
            language="python",
            instructions=(
                "You are a security auditor. Find all security vulnerabilities. "
                "For each issue report: line number, issue_type, severity (low/medium/high/critical), "
                "description, and a concrete suggestion to fix it."
            )
        )
    
    def grade(self, action: Action) -> Reward:
            expected = {
                "sql_injection":     {"line": 14, "severity": "critical"},
                "hardcoded_secret":  {"line": 6,  "severity": "high"},
                "missing_auth":      {"line": 8,  "severity": "high"},
            }

            detection_score = 0.0
            severity_score = 0.0
            suggestion_score = 0.0
            found = []

            for issue in action.issues:
                if issue.issue_type in expected:
                    found.append(issue.issue_type)
                    detection_score += 1.0

                    # severity check
                    if issue.severity == expected[issue.issue_type]["severity"]:
                        severity_score += 1.0

                    # suggestion check — reward any non-empty suggestion
                    if issue.suggestion and len(issue.suggestion) > 10:
                        suggestion_score += 1.0

            n = len(expected)
            detection  = round(detection_score / n, 2)
            severity   = round(severity_score / n, 2)
            suggestion = round(suggestion_score / n, 2)

            # weighted final score
            score = round(
                detection  * 0.5 +
                severity   * 0.3 +
                suggestion * 0.2,
                2
            )

            return Reward(
                score=score,
                breakdown={
                    "detected": found,
                    "missed": list(set(expected.keys()) - set(found)),
                    "detection_score": detection,
                    "severity_score": severity,
                    "suggestion_score": suggestion
                },
                feedback=f"Detected {len(found)}/{n} vulnerabilities. Severity accuracy: {severity}. Fix quality: {suggestion}"
            )