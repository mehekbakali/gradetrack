"""Tests for GradeTrack's grade calculation functions."""

import pytest

from grades import (
    calculate_weighted_grade,
    get_letter_grade,
    calculate_required_final,
)


def test_weighted_grade():
    categories = [
        {"grade": 95, "weight": 30},
        {"grade": 85, "weight": 20},
        {"grade": 90, "weight": 50},
    ]
    assert calculate_weighted_grade(categories) == pytest.approx(90.5)


def test_partial_weights():
    categories = [
        {"grade": 90, "weight": 30},
        {"grade": 80, "weight": 20},
    ]
    assert calculate_weighted_grade(categories) == pytest.approx(86.0)


def test_empty_categories():
    assert calculate_weighted_grade([]) == 0.0


def test_zero_weight():
    categories = [{"grade": 95, "weight": 0}]
    assert calculate_weighted_grade(categories) == 0.0


def test_invalid_grade():
    with pytest.raises(ValueError):
        calculate_weighted_grade([{"grade": 110, "weight": 50}])


def test_invalid_weight():
    with pytest.raises(ValueError):
        calculate_weighted_grade([{"grade": 90, "weight": -10}])


def test_excessive_total_weight():
    categories = [
        {"grade": 90, "weight": 60},
        {"grade": 80, "weight": 50},
    ]
    with pytest.raises(ValueError):
        calculate_weighted_grade(categories)


@pytest.mark.parametrize(
    "grade, expected",
    [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (59, "F")],
)
def test_letter_grade(grade, expected):
    assert get_letter_grade(grade) == expected


def test_required_final():
    assert calculate_required_final(94.5, 95, 20) == pytest.approx(97.0)


def test_zero_final_weight():
    with pytest.raises(ValueError):
        calculate_required_final(90, 95, 0)
