# GradeTrack Agent Instructions

## Project Overview

GradeTrack is a Python command-line application for tracking weighted course grades and calculating required final exam scores. It uses local JSON storage and has no external runtime dependencies.

## Development Environment

- Use Python 3.12.
- Use uv for dependency and environment management.
- Use pytest for automated testing.
- Maintain compatibility with macOS, Windows, and Linux.

## Setup and Execution

Install the project dependencies:

    uv sync --locked

Display available commands:

    uv run python gradetrack.py --help

Run the complete test suite:

    uv run python -m pytest tests/ -v

## File Responsibilities

- gradetrack.py: Command-line argument parsing, command execution, input validation, and user-facing output.
- grades.py: Grade calculations, percentage validation, letter grades, and required final exam scores.
- storage.py: Loading and saving course data using JSON.
- tests/test_grades.py: Unit tests for grade calculations.
- tests/test_storage.py: Tests for JSON storage and persistence.
- tests/test_cli.py: Tests for command-line functionality and error handling.
- .github/workflows/ci.yml: Automated testing through GitHub Actions.
- pyproject.toml: Project configuration and dependencies.
- uv.lock: Locked dependency versions.
- README.md: Installation instructions, usage examples, and limitations.
- AI_USAGE.md: Retrospective documentation of AI assistance.

## Coding Conventions

- Follow PEP 8 naming and formatting conventions.
- Use descriptive variable and function names.
- Include docstrings for modules, classes, and functions.
- Keep grade calculations separate from command-line and storage logic.
- Prefer readable, straightforward implementations.
- Use Python's standard library whenever practical.
- Avoid unnecessary dependencies and unrelated changes.

## Application Rules

- Percentage grades must be between 0 and 100.
- Category weights must be greater than zero.
- Total recorded category weights cannot exceed 100%.
- Current grades are normalized using the total recorded weight.
- Final exam calculations require recorded weights and final exam weight to total 100%.
- Duplicate course names and duplicate grade categories must be rejected.
- Courses without recorded grades must not be displayed as failing.
- Invalid user input should produce clear error messages.
- Successful commands return exit status 0.
- Handled application errors return exit status 1.

## Testing Requirements

- Run the complete test suite before committing changes.
- Add meaningful tests for new functionality and bug fixes.
- Test successful operations, invalid inputs, and boundary conditions.
- Use pytest temporary directories for storage tests.
- Never modify actual user grade data during automated testing.
- Do not remove or weaken existing tests simply to make a change pass.

## Protected Data and Configuration

- Never commit grades.json or personal academic information.
- Do not commit virtual environments or generated cache files.
- Preserve existing saved data unless the user explicitly requests deletion.
- Do not silently overwrite corrupted data files.
- Preserve the existing JSON structure unless a documented migration is implemented.
- Maintain the GitHub Actions workflow so tests run on pushes to main.
- Do not manually edit uv.lock; use uv to manage dependencies.

## Workflow for Future Changes

1. Review the relevant implementation and existing tests.
2. Make focused changes that address the requested functionality.
3. Add or update tests as necessary.
4. Run the complete test suite.
5. Update README.md if commands, behavior, or setup instructions change.
6. Use descriptive Git commit messages.
7. Verify that GitHub Actions passes after pushing changes.

Do not introduce unrelated features or redesign the application without approval.
