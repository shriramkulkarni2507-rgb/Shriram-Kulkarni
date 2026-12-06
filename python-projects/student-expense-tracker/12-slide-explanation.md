# Student Expense Tracker — 12-Slide Project Deck

**Python Beginner Project 02 — by Shriram**

---

## Slide 1 — Project title
**Student Expense Tracker**
A simple Python program to record daily spending and understand where money goes.

## Slide 2 — Project idea
Create a program that records a student's expenses, calculates the total amount spent, and displays a simple expense summary.

## Slide 3 — What will the program do?
- Ask for the student's name.
- Ask how many expenses to enter.
- Record an expense name and amount.
- Add all expense amounts.
- Display each expense and total spending.

## Slide 4 — Tools we need
- Python 3
- PyCharm or another Python editor
- A computer
- Basic Python: input(), variables, lists, loops, and print()

## Slide 5 — What information will we enter?
Example expenses: Travel, Food, Books and stationery, Mobile / Internet, and Other.
For each entry, store a description and an amount in rupees.

## Slide 6 — How does the total work?
**Total spending** = Expense 1 + Expense 2 + ... + Expense N.

Example: Travel ₹40 + Food ₹80 + Notes ₹50 = **₹170**.

## Slide 7 — Program flow
1. Start the program.
2. Enter the student's name.
3. Enter the number of expenses.
4. Repeat: enter description and amount.
5. Add each amount to the total.
6. Display the expense list and total.

## Slide 8 — Python concepts used
- input() collects information.
- int() converts the expense count to a whole number.
- float() converts an amount to a number.
- A list stores multiple expenses.
- A for loop repeats data entry.
- sum() adds the amounts.
- print() displays the report.

## Slide 9 — Code: start and collect expenses
```python
name = input("Enter student name: ")
count = int(input("How many expenses? "))

expenses = []

for i in range(count):
    item = input("Enter expense name: ")
    amount = float(input("Enter amount in rupees: "))
    expenses.append((item, amount))
```

## Slide 10 — Code: calculate total
```python
total = 0

for item, amount in expenses:
    total = total + amount

print("Total spending: ₹", round(total, 2))
```

## Slide 11 — Code: display the expense report
```python
print("\n--- STUDENT EXPENSE REPORT ---")
print("Student:", name)

for item, amount in expenses:
    print(item, ": ₹", round(amount, 2))

print("Total spending: ₹", round(total, 2))
```

## Slide 12 — Test and improve
Test with three expenses: ₹40, ₹80, and ₹50. Expected total: **₹170**.

Possible improvements:
- Reject negative amounts.
- Show category-wise totals.
- Save expenses in a file.
- Add dates and monthly summaries.

**Learning goal:** Build it yourself, test it, and practise explaining every line.
