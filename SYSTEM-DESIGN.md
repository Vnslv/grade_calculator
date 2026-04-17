# SYSTEM-DESIGN.md — Student Grade Calculator

---

## Problem Statement

The Student Grade Calculator is a command-line application for students and teachers who need a quick way to input, store, and evaluate grades. It solves the problem of manually computing averages and determining pass/fail status without a dedicated tool. Users can add students, record their subject grades, compute weighted or simple averages, and generate a summary report — all from the terminal, with no internet connection required.

---

## Requirements

### Functional

- [ ] Feature 1: Add a student by name and ID
- [ ] Feature 2: Add grades per subject for a student (numeric, 0–100)
- [ ] Feature 3: Compute the average grade for each student
- [ ] Feature 4: Determine pass/fail status (passing threshold: 75)
- [ ] Feature 5: Display a summary report of all students with their average and status

### Non-Functional

- Language: Python 3
- No external database (use JSON flat file for storage: `data/students.json`)
- Must run locally via the terminal
- No third-party libraries except `pytest` for testing

---

## Architecture & Tech Stack

### Tech Stack

| Layer    | Choice                        |
|----------|-------------------------------|
| Language | Python 3                      |
| Framework| None (pure CLI)               |
| Storage  | JSON flat file (`students.json`) |
| Testing  | pytest                        |

### Project Structure

```
grade_calculator/
├── main.py              # Entry point / CLI menu
├── calculator.py        # Core logic: add student, add grade, compute average
├── storage.py           # Load and save data to/from students.json
├── report.py            # Display summary report
├── data/
│   └── students.json    # Persistent data store
├── tests/
│   └── test_calculator.py
└── requirements.txt
```

---

## Data Model

### Entities

- **Student**: `id` (str), `name` (str), `grades` (dict of subject→score), `average` (float), `status` (str: "Pass" or "Fail")

### Sample JSON structure (`students.json`)

```json
{
  "students": [
    {
      "id": "S001",
      "name": "Juan Dela Cruz",
      "grades": {
        "Math": 88,
        "English": 76,
        "Science": 91
      },
      "average": 85.0,
      "status": "Pass"
    }
  ]
}
```

### Core Functions / CLI Commands

| Command         | Description                                      |
|-----------------|--------------------------------------------------|
| `add_student`   | Prompts for student name and ID, saves to JSON   |
| `add_grade`     | Prompts for student ID, subject, and score       |
| `compute_average` | Calculates mean of all grades for a student   |
| `check_status`  | Returns "Pass" if average >= 75, else "Fail"     |
| `show_report`   | Prints a formatted table of all students         |

---

## Testing Plan

### Unit Tests

- [ ] Adding a valid student saves them to the data store correctly
- [ ] Adding a grade with a valid score (0–100) stores it under the correct subject
- [ ] Adding a grade with an invalid score (e.g., -5 or 110) raises a ValueError
- [ ] `compute_average` returns the correct mean for a known set of grades
- [ ] `check_status` returns "Pass" for average >= 75
- [ ] `check_status` returns "Fail" for average < 75

### Integration Tests

- [ ] Full flow: add student → add grades → compute average → check status → show report

### How to Run

```bash
pip install pytest
pytest tests/ -v
```
