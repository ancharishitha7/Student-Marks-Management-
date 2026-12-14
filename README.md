# Student Marks Management System

A beginner-friendly Python command-line application for recording and reviewing student marks using CSV files.

## Features

- Enter a student's name, roll number, section, and five subject marks manually.
- Generate sample marks for students listed in `student_list.csv`.
- Calculate total marks, average, pass/fail status, and grade.
- Search saved records by roll number.
- Store records in `student_records.csv` for later use.

## Tech Stack

- Python 3
- Python standard library: `csv`, `random`
- CSV files for input and output

No third-party packages are required.

## Project Files

| File | Purpose |
| --- | --- |
| `student_record.py` | Menu-driven application and marks calculations |
| `student_list.csv` | Input list used by Auto Mode |
| `student_records.csv` | Output file containing generated or manually entered records |

## Run Locally

1. Install Python 3.
2. Clone this repository:
   ```bash
   git clone https://github.com/ancharishitha7/Student-Marks-Management-.git
   cd Student-Marks-Management-
   ```
3. Run:
   ```bash
   python student_record.py
   ```

Choose an option from the menu and follow the prompts.

## Grading Logic

The program evaluates five subject marks. A student is marked **Fail** if any subject mark is below 35; otherwise the result is **Pass**. The grade is assigned using the average:

| Average | Grade |
| --- | --- |
| 90 and above | O |
| 75–89.99 | A |
| 60–74.99 | B |
| 45–59.99 | C |
| 35–44.99 | D |
| Below 35 | F |

## Notes

- Auto Mode generates random marks; these are sample values, not actual academic results.
- The application appends records to the output CSV. Avoid rerunning Auto Mode unintentionally if you do not want duplicate sample entries.
- This is a local learning project, not a production student information system. Input validation, duplicate-roll-number handling, and safer CSV update workflows are possible future improvements.
