"""Tests for GradeTrack's command-line interface."""

from gradetrack import main


def run_cli(tmp_path, *args):
    """Run a command using an isolated grade data file."""
    return main(["--file", str(tmp_path / "grades.json"), *args])


def test_add_course(tmp_path, capsys):
    assert run_cli(tmp_path, "add-course", "Math") == 0
    assert "Added course: Math" in capsys.readouterr().out


def test_duplicate_course(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    assert run_cli(tmp_path, "add-course", "Math") == 1
    assert "already exists" in capsys.readouterr().err


def test_add_grade(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    assert run_cli(tmp_path, "add-grade", "Math", "Homework", "95", "30") == 0
    assert "Added grade: Homework" in capsys.readouterr().out


def test_invalid_grade(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    assert run_cli(tmp_path, "add-grade", "Math", "Homework", "120", "30") == 1
    assert "Percentage must be between" in capsys.readouterr().err


def test_excess_weight(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Homework", "90", "60")
    assert run_cli(tmp_path, "add-grade", "Math", "Exam", "95", "50") == 1
    assert "Total category weight cannot exceed" in capsys.readouterr().err


def test_duplicate_category(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Homework", "90", "30")
    assert run_cli(tmp_path, "add-grade", "Math", "homework", "95", "30") == 1
    assert "Grade category already exists" in capsys.readouterr().err


def test_list_courses(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-course", "Python")
    capsys.readouterr()

    assert run_cli(tmp_path, "list-courses") == 0
    assert capsys.readouterr().out.splitlines() == ["Math", "Python"]


def test_show_course(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Homework", "95", "30")
    run_cli(tmp_path, "add-grade", "Math", "Midterm", "85", "30")

    assert run_cli(tmp_path, "show", "Math") == 0
    assert "Current grade: 90.00% (A)" in capsys.readouterr().out


def test_summary(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Homework", "85", "30")
    run_cli(tmp_path, "add-course", "Python")

    assert run_cli(tmp_path, "summary") == 0
    output = capsys.readouterr().out
    assert "Math: 85.00% (B)" in output
    assert "Python: No grades recorded" in output


def test_target_grade(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Coursework", "90", "80")

    assert run_cli(tmp_path, "target", "Math", "--grade", "92", "--weight", "20") == 0
    assert "Required final score: 100.00%" in capsys.readouterr().out


def test_impossible_target(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Coursework", "80", "80")

    assert run_cli(tmp_path, "target", "Math", "--grade", "95", "--weight", "20") == 0
    assert "Target is not achievable" in capsys.readouterr().out


def test_invalid_target_weight(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    run_cli(tmp_path, "add-grade", "Math", "Coursework", "90", "80")

    assert run_cli(tmp_path, "target", "Math", "--grade", "92", "--weight", "30") == 1
    assert "must total 100" in capsys.readouterr().err


def test_missing_course(tmp_path, capsys):
    assert run_cli(tmp_path, "show", "Missing") == 1
    assert "does not exist" in capsys.readouterr().err


def test_remove_course(tmp_path, capsys):
    run_cli(tmp_path, "add-course", "Math")
    assert run_cli(tmp_path, "remove-course", "Math") == 0
    capsys.readouterr()

    run_cli(tmp_path, "list-courses")
    assert "No courses found" in capsys.readouterr().out
