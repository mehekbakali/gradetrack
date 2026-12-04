"""Tests for GradeTrack's JSON storage."""

import pytest

from storage import GradeStorage


def test_missing_file(tmp_path):
    storage = GradeStorage(tmp_path / "grades.json")
    assert storage.load() == {}


def test_save_and_load(tmp_path):
    storage = GradeStorage(tmp_path / "grades.json")
    courses = {
        "IS 4010": [
            {"name": "Labs", "grade": 95, "weight": 30}
        ]
    }

    storage.save(courses)
    assert storage.load() == courses


def test_save_empty_data(tmp_path):
    storage = GradeStorage(tmp_path / "grades.json")
    storage.save({})
    assert storage.load() == {}


def test_update_saved_data(tmp_path):
    storage = GradeStorage(tmp_path / "grades.json")
    storage.save({"Math": []})
    storage.save({"Python": [], "Math": []})

    assert storage.load() == {"Python": [], "Math": []}


def test_corrupted_json(tmp_path):
    filename = tmp_path / "grades.json"
    filename.write_text("invalid JSON")
    storage = GradeStorage(filename)

    with pytest.raises(ValueError):
        storage.load()


def test_invalid_data_structure(tmp_path):
    filename = tmp_path / "grades.json"
    filename.write_text("[]")
    storage = GradeStorage(filename)

    with pytest.raises(ValueError):
        storage.load()
