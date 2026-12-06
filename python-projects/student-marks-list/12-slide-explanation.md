# Student Marks List — 12-Slide Project Deck

**Python beginner project by Shriram**

---

## Slide 1 — Project title
**Student Marks List**  
A simple marksheet generator built with Python.

## Slide 2 — Project idea
The program collects a student's name and subject marks, calculates the total and percentage, and displays a simple result.

## Slide 3 — What the program will do
- Ask for the student's name.
- Take marks in five subjects.
- Calculate total marks and percentage.
- Check whether the student passes.
- Print a clear marksheet.

## Slide 4 — Tools we need
- Python 3
- PyCharm or another Python editor
- A computer
- Basic knowledge of input(), variables, and if/else

## Slide 5 — Information we will enter
The program uses five subjects: English, Mathematics, Science, Computer Science, and Social Studies. Each subject is marked out of 100.

## Slide 6 — How the calculations work
- **Total** = sum of all five subject marks.
- **Maximum marks** = 500.
- **Percentage** = total ÷ 500 × 100.

Example: 400 ÷ 500 × 100 = **80%**.

## Slide 7 — Program flow
1. Start the program.
2. Enter the student's name.
3. Enter marks for all five subjects.
4. Calculate total and percentage.
5. Check the pass condition.
6. Display the marksheet.

## Slide 8 — Python concepts used
- input() to collect information.
- int() to convert marks into whole numbers.
- Variables to store the name and marks.
- + to calculate the total.
- if/else to decide the result.
- print() to display the marksheet.

## Slide 9 — Starter code: collect input
```python
name = input("Enter student name: ")

english = int(input("English marks: "))
maths = int(input("Mathematics marks: "))
science = int(input("Science marks: "))
computer = int(input("Computer Science marks: "))
social = int(input("Social Studies marks: "))
```

## Slide 10 — Starter code: calculate result
```python
total = english + maths + science + computer + social
percentage = (total / 500) * 100

if (english >= 35 and maths >= 35 and science >= 35
        and computer >= 35 and social >= 35):
    result = "PASS"
else:
    result = "NEEDS IMPROVEMENT"
```

## Slide 11 — Display the marksheet
```python
print("\\n----- STUDENT MARKSHEET -----")
print("Student:", name)
print("English:", english)
print("Mathematics:", maths)
print("Science:", science)
print("Computer Science:", computer)
print("Social Studies:", social)
print("Total:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Result:", result)
```

## Slide 12 — Test and improve
**Test the program** with different marks, including a subject below 35.

Possible future improvements:
- Validate marks so they stay between 0 and 100.
- Assign grades such as A, B, C, and D.
- Save marksheets to a file.
- Support multiple students.

**Learning goal:** Build the program, test it yourself, and be able to explain every line of code.
