# Student Marks List
# Beginner Python project

name = input("Enter student name: ")

english = int(input("English marks (0-100): "))
maths = int(input("Mathematics marks (0-100): "))
science = int(input("Science marks (0-100): "))
computer = int(input("Computer Science marks (0-100): "))
social = int(input("Social Studies marks (0-100): "))

total = english + maths + science + computer + social
percentage = (total / 500) * 100

if (english >= 35 and maths >= 35 and science >= 35
        and computer >= 35 and social >= 35):
    result = "PASS"
else:
    result = "NEEDS IMPROVEMENT"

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
