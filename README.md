# GradeTrack

## Project Description

GradeTrack is a Python command-line application designed to help college students organize their course grades, monitor academic performance, and determine the scores they need on final exams to achieve their desired course grades. Students can create courses, record weighted grade categories, view current averages, and calculate required final exam scores.

The application uses weighted-average calculations to account for different grading categories, such as homework, quizzes, projects, and exams. Course information is stored locally in a JSON file, allowing students to access their previously recorded grades between sessions without entering the same information repeatedly.

## Installation

### Requirements

- Python 3.12
- uv package manager
- Git

Clone the repository:

```bash
git clone https://github.com/mehekbakali/gradetrack.git
cd gradetrack
```

Install Python and the project dependencies:

```bash
uv python install 3.12
uv sync --locked
```

Verify that the application is working:

```bash
uv run python gradetrack.py --help
```

## Usage

GradeTrack supports the following commands:

| Command | Description |
| --- | --- |
| add-course | Create a new course |
| add-grade | Record a weighted grade category |
| list-courses | List all saved courses |
| show | Display grades for a specific course |
| summary | Display current averages for all courses |
| target | Calculate the final exam score needed for a target grade |
| remove-course | Delete a course and its recorded grades |
| --help | Display available commands |

### Example 1: Track Grades for a Course

Create a Business Analytics course:

```bash
uv run python gradetrack.py add-course "Business Analytics"
```

Record three graded categories:

```bash
uv run python gradetrack.py add-grade "Business Analytics" "Homework" 95 30
uv run python gradetrack.py add-grade "Business Analytics" "Quizzes" 85 20
uv run python gradetrack.py add-grade "Business Analytics" "Midterm" 90 30
```

The last two arguments represent the percentage grade and category weight.

View the current course grade:

```bash
uv run python gradetrack.py show "Business Analytics"
```

Expected output:

```text
Course: Business Analytics
Homework: 95.00% (weight: 30.00%)
Quizzes: 85.00% (weight: 20.00%)
Midterm: 90.00% (weight: 30.00%)
Total recorded weight: 80.00%
Current grade: 90.62% (A)
```

### Example 2: Calculate a Required Final Exam Score

Suppose the final exam is worth 20% of the course grade, and the student wants to finish with a 92%.

```bash
uv run python gradetrack.py target "Business Analytics" --grade 92 --weight 20
```

Expected output:

```text
Course: Business Analytics
Current grade: 90.62%
Target grade: 92.00%
Final exam weight: 20.00%
Required final score: 97.50%
```

The application also identifies when a target is mathematically impossible or already secured.

### Example 3: Monitor Multiple Courses

Create another course and record a grade:

```bash
uv run python gradetrack.py add-course "Database Management"
uv run python gradetrack.py add-grade "Database Management" "Projects" 88 40
```

Display a summary of both courses:

```bash
uv run python gradetrack.py summary
```

Expected output:

```text
GradeTrack Course Summary
Business Analytics: 90.62% (A)
Database Management: 88.00% (B)
```

To list saved courses:

```bash
uv run python gradetrack.py list-courses
```

To remove a course:

```bash
uv run python gradetrack.py remove-course "Database Management"
```

Removing a course permanently deletes its recorded grades.

## Grade Calculations

The current course grade is calculated by dividing the sum of each category grade multiplied by its weight by the total recorded weight.

The required final exam score is calculated using:

    Required score = (Target grade - Current grade * (1 - Final weight)) / Final weight

Final weight is expressed as a decimal in this formula.

GradeTrack uses the following letter grade scale:

| Percentage | Letter Grade |
| --- | --- |
| 90-100 | A |
| 80 to below 90 | B |
| 70 to below 80 | C |
| 60 to below 70 | D |
| Below 60 | F |

## Project Structure

```text
gradetrack/
├── gradetrack.py
├── grades.py
├── storage.py
├── tests/
│   ├── test_grades.py
│   ├── test_storage.py
│   └── test_cli.py
├── .github/workflows/ci.yml
├── pyproject.toml
├── uv.lock
├── AGENTS.md
├── AI_USAGE.md
└── README.md
```

- gradetrack.py: Command-line interface and input validation.
- grades.py: Weighted averages, letter grades, and final exam calculations.
- storage.py: JSON data persistence.
- tests/: Automated tests for calculations, storage, and CLI functionality.

## Testing

Run the automated test suite:

```bash
uv run python -m pytest tests/ -v
```

The tests cover grade calculations, data persistence, command-line operations, invalid inputs, and boundary conditions.

GitHub Actions automatically runs the test suite on pushes and pull requests targeting the main branch.

## Data Storage

Course information is stored locally in grades.json. This file is excluded from version control to prevent personal academic information from being uploaded to GitHub.

An alternative data file can be specified:

```bash
uv run python gradetrack.py --file sample.json list-courses
```

## Limitations and Future Improvements

- The application tracks category averages rather than individual assignments.
- Letter grades use a fixed A-F scale without plus or minus grades.
- Course names are case-sensitive.
- Duplicate grade categories are not permitted.
- Final exam calculations require recorded category weights and the final exam weight to total 100%.
- Data is stored locally rather than synchronized across devices.
- Future improvements could include editing existing categories, customizable grading scales, GPA calculations, and a graphical user interface.

## Course Information

Developed as an individual final capstone project for IS 4010.
