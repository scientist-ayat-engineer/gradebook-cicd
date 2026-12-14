from fastapi.testclient import TestClient

from gradebook.api import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_home_page_and_static_files():
    home = client.get("/")
    assert home.status_code == 200
    assert "GradeBook" in home.text
    assert client.get("/static/style.css").status_code == 200
    assert client.get("/static/script.js").status_code == 200


def test_grade_endpoint():
    r = client.post("/api/grade", json={"name": "Ayesha", "scores": [85, 92, 78]})
    assert r.status_code == 200
    assert r.json() == {
        "name": "Ayesha",
        "subjects": 3,
        "average": 85.0,
        "grade": "B",
        "passed": True,
    }


def test_grade_endpoint_boundary_is_an_a():
    """A student whose average is exactly 90 must get an A."""
    r = client.post("/api/grade", json={"scores": [90, 90]})
    assert r.json()["grade"] == "A"


def test_grade_endpoint_fail_result():
    r = client.post("/api/grade", json={"scores": [30, 40]})
    assert r.json()["grade"] == "F"
    assert r.json()["passed"] is False


def test_grade_rejects_bad_marks():
    assert client.post("/api/grade", json={"scores": [101]}).status_code == 422
    assert client.post("/api/grade", json={"scores": [-5]}).status_code == 422
    assert client.post("/api/grade", json={"scores": []}).status_code == 422


def test_class_report():
    body = {
        "students": [
            {"name": "Ayesha", "scores": [90, 95, 100]},
            {"name": "Bilal", "scores": [40, 45, 50]},
        ]
    }
    r = client.post("/api/class", json=body)
    assert r.status_code == 200
    data = r.json()
    assert data["class_average"] == 70.0
    assert data["top_student"] == "Ayesha"
    assert data["passed_count"] == 1
    assert data["total"] == 2
    assert data["students"][0] == {"name": "Ayesha", "average": 95.0, "grade": "A", "passed": True}


def test_class_report_rejects_duplicate_and_empty_names():
    dup = {"students": [{"name": "Sara", "scores": [50]}, {"name": "sara", "scores": [60]}]}
    assert client.post("/api/class", json=dup).status_code == 400
    empty = {"students": [{"name": "   ", "scores": [50]}]}
    assert client.post("/api/class", json=empty).status_code == 400
