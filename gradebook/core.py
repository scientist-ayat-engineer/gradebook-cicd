"""Core grading logic (pure functions, easy to test)."""
from __future__ import annotations

from typing import Dict, List

PASS_MARK = 50.0


def _validate_score(score: float) -> float:
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError(f"Score must be a number, got {type(score).__name__}")
    if not 0 <= score <= 100:
        raise ValueError(f"Score must be between 0 and 100, got {score}")
    return float(score)


def calculate_average(scores: List[float]) -> float:
    """Return the average of a list of scores, rounded to 2 decimals."""
    if not scores:
        raise ValueError("At least one score is required")
    checked = [_validate_score(s) for s in scores]
    return round(sum(checked) / len(checked), 2)


def get_grade(score: float) -> str:
    """Convert a numeric score (0-100) into a letter grade."""
    score = _validate_score(score)
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def is_passing(score: float, pass_mark: float = PASS_MARK) -> bool:
    """True when the score is at or above the pass mark."""
    return _validate_score(score) >= pass_mark


def class_summary(students: Dict[str, List[float]]) -> dict:
    """Summarise a whole class.

    Returns the average and grade of every student, the class average
    and the name of the top student.
    """
    if not students:
        raise ValueError("At least one student is required")

    results = {}
    for name, scores in students.items():
        avg = calculate_average(scores)
        results[name] = {"average": avg, "grade": get_grade(avg), "passed": is_passing(avg)}

    class_average = round(sum(r["average"] for r in results.values()) / len(results), 2)
    top = max(results, key=lambda n: results[n]["average"])
    return {"students": results, "class_average": class_average, "top_student": top}
