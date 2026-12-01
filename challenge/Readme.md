🐍 Python Coding Challenges — 3 Level Practice
Build logic. Write clean code. Find bugs. Become an independent problem solver.

Goal: Improve Python coding skills, logical thinking, debugging, and problem-solving abilities through three practical challenges.

🎯 Challenge Roadmap
Challenge	Level	Main Focus	Marks
01	Easy	Logic Building	40
02	Medium	Functions & Debugging	40
03	Hard	REST APIs & HTTP Integration	40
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
🔴 Challenge 03 — Python REST API Integration

Level: Hard
Concepts: HTTP, REST APIs, Requests, JSON, Query Parameters, Status Codes,
Error Handling, Testing

Build a command-line weather application that searches for a city and displays
its current conditions and daily forecast by integrating two real API
endpoints. Start with the no-key Open-Meteo APIs, then practise concepts such
as headers, authentication, pagination, and building your own API in optional
extensions.

The full project brief, endpoint details, learning stages, error cases, test
requirements, extensions, and evaluation rubric are in
`third_challenge/README.md`.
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
Understand the request-response flow.
Explore the geocoding and forecast endpoints.
Build and test the API client.
Handle HTTP, network, JSON, and input errors.
Build the command-line menu.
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
Understand how Python clients integrate with REST APIs.
Identify and fix common programming bugs.
Handle edge cases and invalid inputs.
Build small real-world Python applications.

Yaaddehani × Python Practice

Think logically. Code independently. Debug confidently. Build consistently. 🚀