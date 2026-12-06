# Project 4: Student Attendance Management System — 12 Slides

## Slide 1: Title
**Student Attendance Management System**
- Project 4 of 20 Python projects
- Language: Python
- Beginner-friendly console application

## Slide 2: Introduction
A Student Attendance Management System records whether students are present or absent. It helps teachers maintain records and calculate attendance percentages.

## Slide 3: Problem Statement
Manual attendance records can take time to maintain. Finding a student's record and calculating percentages can also be difficult. This project demonstrates how Python can organize these tasks.

## Slide 4: Objectives
- Add students using roll number and name
- Mark a student Present or Absent
- Display an attendance report
- Search for a student
- Calculate attendance percentage

## Slide 5: Main Features
1. Add Student
2. Mark Attendance
3. View Attendance Report
4. Search Student
5. Exit the application

## Slide 6: Tools and Technologies
- Python 3
- PyCharm or another Python editor
- Console / terminal
- No external packages required

## Slide 7: Data Storage
The program uses a Python dictionary named `attendance_records`. Each roll number is a unique key. The student's name, present count and absent count are stored as values.
```python
attendance_records = {
    "101": {"name": "Aarav", "present": 8, "absent": 2}
}
```

## Slide 8: Attendance Percentage
**Attendance Percentage = (Present Days / Total Recorded Days) × 100**

Example: 8 present days and 2 absent days:
(8 / 10) × 100 = **80%**

## Slide 9: Python Concepts Used
- Variables and input()
- Dictionaries
- Functions
- if / elif / else conditions
- while loop and for loop
- Arithmetic operations
- f-strings

## Slide 10: Program Workflow
1. Start the program
2. Display the menu
3. Read the user's choice
4. Perform the selected task
5. Return to the menu
6. Exit when option 5 is selected

## Slide 11: Testing and Sample Output
Test: Add roll number 101, name Aarav; mark Present eight times and Absent two times; view the report.
```text
Roll No. | Name  | Present | Absent | Attendance %
101      | Aarav | 8       | 2      | 80.0%
```
Also test an unknown roll number, an invalid attendance choice and an empty student list.

## Slide 12: Conclusion and Future Improvements
This project demonstrates how Python can maintain basic attendance records and calculate percentages.
**Future improvements:** permanent file/database storage, dates for each entry, monthly reports, a graphical interface and configurable low-attendance warnings.

**Current limitation:** Records are stored in memory and are cleared when the program closes. This is a learning prototype, not a complete institutional attendance system.
