"""Web API and website for GradeBook (FastAPI).

Run:  uvicorn gradebook.api:app --reload
"""
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import __version__
from .core import calculate_average, class_summary, get_grade, is_passing

WEB_DIR = Path(__file__).resolve().parent.parent / "web"

Mark = Annotated[float, Field(ge=0, le=100)]

app = FastAPI(title="GradeBook", version=__version__)


class GradeRequest(BaseModel):
    name: str = Field("Student", max_length=60)
    scores: list[Mark] = Field(..., min_length=1, max_length=50)


class StudentIn(BaseModel):
    name: str = Field(..., max_length=60)
    scores: list[Mark] = Field(..., min_length=1, max_length=50)


class ClassRequest(BaseModel):
    students: list[StudentIn] = Field(..., min_length=1, max_length=100)


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "version": __version__}


@app.post("/api/grade")
def grade(payload: GradeRequest) -> dict:
    """Average, letter grade and pass/fail for one student."""
    average = calculate_average(payload.scores)
    return {
        "name": payload.name.strip() or "Student",
        "subjects": len(payload.scores),
        "average": average,
        "grade": get_grade(average),
        "passed": is_passing(average),
    }


@app.post("/api/class")
def class_report(payload: ClassRequest) -> dict:
    """Report for a whole class: every student, the class average and the top student."""
    names = [s.name.strip() for s in payload.students]
    if any(not n for n in names):
        raise HTTPException(status_code=400, detail="Student names cannot be empty.")
    if len({n.lower() for n in names}) != len(names):
        raise HTTPException(status_code=400, detail="Student names must be unique.")

    summary = class_summary({n: s.scores for n, s in zip(names, payload.students, strict=True)})
    rows = [{"name": n, **summary["students"][n]} for n in names]
    return {
        "students": rows,
        "class_average": summary["class_average"],
        "top_student": summary["top_student"],
        "passed_count": sum(1 for r in rows if r["passed"]),
        "total": len(rows),
    }


app.mount("/static", StaticFiles(directory=WEB_DIR), name="static")
