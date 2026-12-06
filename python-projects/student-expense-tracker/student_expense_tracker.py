# Student Expense Tracker
# Beginner Python project

name = input("Enter student name: ")
count = int(input("How many expenses do you want to enter? "))

expenses = []

for i in range(count):
    print("\nExpense", i + 1)
    item = input("Enter expense name: ")
    amount = float(input("Enter amount in rupees: "))
    expenses.append((item, amount))

# Calculate total spending
total = 0
for item, amount in expenses:
    total = total + amount

# Display the expense report
print("\n--- STUDENT EXPENSE REPORT ---")
print("Student:", name)

for item, amount in expenses:
    print(item, ": ₹", round(amount, 2))

print("Total spending: ₹", round(total, 2))
