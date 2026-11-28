🐍 Python Coding Challenges — 3 Level Practice
Build logic. Write clean code. Find bugs. Become an independent problem solver.

Goal: Improve Python coding skills, logical thinking, debugging, and problem-solving abilities through three practical challenges.

🎯 Challenge Roadmap
Challenge	Level	Main Focus	Marks
01	Easy	Logic Building	40
02	Medium	Functions & Debugging	40
03	Hard	Problem Solving & OOP	40
Total			120
🟢 Challenge 01 — Student Marks Analyzer

Level: Easy
Concepts: Variables, Lists, Loops, Conditions, Basic Calculations

Problem Statement

Create a Python program that analyzes student marks using the following list:

python
marks = [45, 78, 32, 90, 55, 20, 88]


Your program should calculate:

Total marks.
Average marks.
Highest marks.
Lowest marks.
Number of passed students.
Number of failed students.

Passing marks = 40

Expected Output
text
Total Marks: 408
Average Marks: 58.28
Highest Marks: 90
Lowest Marks: 20
Passed Students: 5
Failed Students: 2

Rules
Do not use sum().
Do not use max().
Do not use min().
Use loops and conditional statements.
Perform calculations manually.
Bonus Tasks
Display the names of passed students.
Display the names of failed students.
Find the second-highest mark.
Handle an empty marks list.
🟡 Challenge 02 — Employee Salary Analyzer

Level: Medium
Concepts: Functions, Dictionaries, Loops, Conditions, Return Values, Debugging

Problem Statement

Create a Python program that manages and analyzes employee salaries.

Use the following data:

python
employees = {
    "Ali": 50000,
    "Ahmed": 65000,
    "Sara": 75000,
    "Usman": 40000,
    "Ayesha": 90000
}


Your program should:

Display all employee names and salaries.
Calculate total salary expenditure.
Calculate average salary.
Find the highest-paid employee.
Find the lowest-paid employee.
Count employees earning more than 60000.
Increase every employee's salary by 10%.
Return the updated employee dictionary.
Expected Output
text
Total Salary: 320000
Average Salary: 64000
Highest Paid: Ayesha - 90000
Lowest Paid: Usman - 40000
Employees earning above 60000: 3

Updated Salaries:
Ali: 55000
Ahmed: 71500
Sara: 82500
Usman: 44000
Ayesha: 99000

Required Functions

Create separate functions for:

python
def calculate_total(employees):
    pass

def calculate_average(employees):
    pass

def find_highest_paid(employees):
    pass

def find_lowest_paid(employees):
    pass

def count_high_earners(employees):
    pass

def update_salaries(employees):
    pass

Rules
Use functions for every operation.
Use dictionary iteration.
Use meaningful variable names.
Return results instead of printing everything inside functions.
Avoid unnecessary global variables.
Bonus Tasks
Add a new employee.
Remove an employee.
Search for an employee.
Handle an empty dictionary.
Validate salary values.
🔴 Challenge 03 — Personal Expense Tracker

Level: Hard
Concepts: OOP, Classes, Objects, Lists, Dictionaries, Functions, Error Handling, Problem Solving

Problem Statement

Build a command-line Personal Expense Tracker using Python.

The application should allow users to manage their daily expenses.

Required Features
1. Add Expense

Allow users to enter:

Expense title.
Amount.
Category.
Date.

Example:

text
Title: Lunch
Amount: 500
Category: Food
Date: 2026-11-29

2. View All Expenses

Display all saved expenses.

text
1. Lunch - 500 - Food
2. Transport - 300 - Travel
3. Internet - 2000 - Bills

3. Calculate Total Expenses

Calculate the total amount spent.

4. Category-wise Analysis

Calculate expenses for each category.

text
Food: 500
Travel: 300
Bills: 2000

5. Search Expenses

Search expenses using their title or category.

6. Delete Expense

Allow users to delete an expense.

7. Monthly Expense Report

Display the total expenses for a selected month.

8. Budget Management

Allow users to set a monthly budget.

Display:

Total budget.
Total expenses.
Remaining budget.
Budget exceeded warning.
Required OOP Structure

Create an Expense class:

python
class Expense:
    def __init__(self, title, amount, category, date):
        pass


Create an ExpenseTracker class:

python
class ExpenseTracker:
    def __init__(self):
        pass

    def add_expense(self):
        pass

    def view_expenses(self):
        pass

    def calculate_total(self):
        pass

    def category_analysis(self):
        pass

    def search_expense(self):
        pass

    def delete_expense(self):
        pass

    def monthly_report(self):
        pass

    def set_budget(self):
        pass

Application Menu
text
========== EXPENSE TRACKER ==========

1. Add Expense
2. View Expenses
3. Calculate Total
4. Category Analysis
5. Search Expense
6. Delete Expense
7. Monthly Report
8. Set Monthly Budget
9. Exit

Choose an option:

Rules
Use classes and objects.
Use separate methods for each operation.
Use lists or dictionaries to store expenses.
Handle invalid user input.
Handle negative expense amounts.
Handle missing search results.
Use appropriate exception handling.
Keep your code organized and readable.
Bonus Tasks
Save expenses in a JSON file.
Load expenses when the program starts.
Add expense editing functionality.
Export reports to CSV.
Add unit tests.
Create a simple graphical interface.
📊 Evaluation Criteria

Each challenge will be evaluated on the following criteria:

Criteria	Marks
Logic Building	10
Bug-Free Implementation	10
Concept Understanding	10
Code Structure & Readability	10
Total	40

Overall Score: 120 Marks

📅 Progress Tracker
Challenge 01
Understand problem statement.
Plan the logic.
Write code independently.
Test the output.
Fix bugs.
Submit for review.

Score: ___ / 40

Challenge 02
Understand problem statement.
Plan functions.
Implement dictionary operations.
Test all functions.
Fix bugs.
Submit for review.

Score: ___ / 40

Challenge 03
Understand OOP concepts.
Design classes.
Implement required methods.
Build application menu.
Handle errors.
Test the complete application.
Submit for review.

Score: ___ / 40

🧠 Learning Rules
Don't copy solutions from the internet.
Try to solve every problem independently.
Understand the logic before writing code.
Don't ignore bugs; investigate their root cause.
Test edge cases.
Write readable and reusable code.
If stuck, ask for hints instead of complete solutions.
Refactor your code after solving the problem.
🏆 Final Goal

After completing all three challenges, you should be able to:

Convert problem statements into logical steps.
Write Python code independently.
Understand and use functions effectively.
Work with lists and dictionaries.
Understand basic Object-Oriented Programming.
Identify and fix common programming bugs.
Handle edge cases and invalid inputs.
Build small real-world Python applications.

Yaaddehani × Python Practice

Think logically. Code independently. Debug confidently. Build consistently. 🚀