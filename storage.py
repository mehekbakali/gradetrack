"""Manage GradeTrack data using a local JSON file."""

import json
from pathlib import Path

from grades import calculate_weighted_grade


class GradeStorage:
    """Load and save course information."""

    def __init__(self, filename="grades.json"):
        """Initialize storage with a file location."""
        self.filename = Path(filename)

    def validate_data(self, courses):
        """Validate the structure and values of saved course data."""
        if not isinstance(courses, dict):
            raise ValueError("Grade data must be a dictionary.")

        for name, categories in courses.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid course name in grade data.")

            if not isinstance(categories, list):
                raise ValueError("Course categories must be a list.")

            seen = set()

            for category in categories:
                if not isinstance(category, dict):
                    raise ValueError("Invalid grade category.")

                if not {"name", "grade", "weight"}.issubset(category):
                    raise ValueError("Grade category is missing required fields.")

                name = category["name"]

                if not isinstance(name, str) or not name.strip():
                    raise ValueError("Invalid category name.")

                if name.lower() in seen:
                    raise ValueError("Duplicate grade category.")

                seen.add(name.lower())

                for field in ("grade", "weight"):
                    if type(category[field]) not in (int, float):
                        raise ValueError("Grades and weights must be numbers.")

                if category["weight"] <= 0:
                    raise ValueError("Category weight must be greater than zero.")

            calculate_weighted_grade(categories)

    def load(self):
        """Load saved courses or return an empty dictionary."""
        if not self.filename.exists():
            return {}

        try:
            with self.filename.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError("Grade data file contains invalid JSON.") from error

        self.validate_data(data)
        return data

    def save(self, courses):
        """Validate and save course information as formatted JSON."""
        self.validate_data(courses)

        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)
