"""Manage GradeTrack data using a local JSON file."""

import json
from pathlib import Path


class GradeStorage:
    """Load and save course information."""

    def __init__(self, filename="grades.json"):
        """Initialize storage with a file location."""
        self.filename = Path(filename)

    def load(self):
        """Load saved courses or return an empty dictionary."""
        if not self.filename.exists():
            return {}

        try:
            with self.filename.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            raise ValueError("Grade data file contains invalid JSON.")

        if not isinstance(data, dict):
            raise ValueError("Grade data must be a dictionary.")

        return data

    def save(self, courses):
        """Save course information as formatted JSON."""
        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)
