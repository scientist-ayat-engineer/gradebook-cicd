import pytest

from gradebook.core import calculate_average, class_summary, get_grade, is_passing


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),      # boundary: 90 is an A
        (89.99, "B"),
        (80, "B"),      # boundary
        (79.5, "C"),
        (70, "C"),      # boundary
        (69, "D"),
        (60, "D"),      # boundary
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_get_grade_boundaries(score, expected):
    assert get_grade(score) == expected


def test_calculate_average():
    assert calculate_average([80, 90, 100]) == 90.0


def test_calculate_average_rounds_to_two_decimals():
    assert calculate_average([85, 90, 91]) == 88.67


def test_calculate_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


@pytest.mark.parametrize("bad", [-1, 100.5, 1000])
def test_scores_must_be_between_0_and_100(bad):
    with pytest.raises(ValueError):
        get_grade(bad)
    with pytest.raises(ValueError):
        calculate_average([50, bad])


def test_score_must_be_a_number():
    with pytest.raises(TypeError):
        get_grade("90")
    with pytest.raises(TypeError):
        get_grade(True)


def test_is_passing():
    assert is_passing(50) is True
    assert is_passing(49.9) is False
    assert is_passing(40, pass_mark=40) is True


def test_class_summary():
    summary = class_summary({"Ayesha": [90, 95, 100], "Bilal": [40, 45, 50]})
    assert summary["students"]["Ayesha"] == {"average": 95.0, "grade": "A", "passed": True}
    assert summary["students"]["Bilal"] == {"average": 45.0, "grade": "F", "passed": False}
    assert summary["class_average"] == 70.0
    assert summary["top_student"] == "Ayesha"


def test_class_summary_needs_students():
    with pytest.raises(ValueError):
        class_summary({})
