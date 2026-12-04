"""Core grade calculation functions for GradeTrack."""

import math


def validate_percentage(value):
    """Ensure a percentage is between 0 and 100."""
    if not math.isfinite(value) or not 0 <= value <= 100:
        raise ValueError("Percentage must be between 0 and 100.")


def calculate_weighted_grade(categories):
    """Calculate the weighted average of graded categories."""
    total_weight = 0
    weighted_sum = 0

    for category in categories:
        grade = category["grade"]
        weight = category["weight"]

        validate_percentage(grade)
        validate_percentage(weight)

        weighted_sum += grade * weight
        total_weight += weight

    if total_weight > 100:
        raise ValueError("Total category weight cannot exceed 100.")

    if total_weight == 0:
        return 0.0

    return weighted_sum / total_weight


def get_letter_grade(grade):
    """Convert a percentage into a letter grade."""
    validate_percentage(grade)

    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 70:
        return "C"
    elif grade >= 60:
        return "D"
    else:
        return "F"


def calculate_required_final(current_grade, target_grade, final_weight):
    """Calculate the final exam score needed for a target grade."""
    validate_percentage(current_grade)
    validate_percentage(target_grade)
    validate_percentage(final_weight)

    if final_weight == 0:
        raise ValueError("Final exam weight must be greater than zero.")

    weight = final_weight / 100

    return (target_grade - current_grade * (1 - weight)) / weight
