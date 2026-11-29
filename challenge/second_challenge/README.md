# Challenge 02: Employee Salary Analyzer

Practice Python functions, dictionaries, iteration, and return values by
building a small employee salary analyzer.

## Problem

Use this employee dictionary:

```python
employees = {
    "Ali": 50000,
    "Ahmed": 65000,
    "Sara": 75000,
    "Usman": 40000,
    "Ayesha": 90000,
}
```

Write a program that displays every employee's name and salary, calculates
salary statistics, counts employees earning more than 60,000, and increases
each salary by 10%.

## Required functions

Create a separate function for each operation:

```python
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
```

Each function should return its result rather than printing it. The highest-
and lowest-paid functions should return both the employee name and salary.
The salary update function should return the updated employee dictionary.

## Expected results

```text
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
```

Also display all employee names and their original salaries as part of the
program output.

## Guidelines

- Use functions for the operations and iterate over the dictionary.
- Choose meaningful variable names.
- Return calculated results instead of printing inside the functions.
- Avoid unnecessary global variables.
- Count only salaries strictly greater than 60,000.
- Increase salaries by 10%.

## Bonus practice

- Add a new employee.
- Remove an employee.
- Search for an employee by name.
- Handle an empty employee dictionary.
- Validate salary values, including invalid or negative values.

## Run

Run the CLI portal from this directory:

```bash
python main.py
```

Use the menu to view payroll details, expense totals by category, or annual
leave balances. `main.py` handles the CLI, while `payroll.py` loads and
calculates the data.

## Extension: payroll, leave, and expense analysis

The employee CSV also includes `Department`, `AnnualIncrementPercent`, and
`AnnualLeaveAllowance` columns. For example, an increment value of `5` means
a 5% increase. The script calculates each employee's salary after the increase.

The separate `data/Leaves.csv` file records leave requests. `EmployeeID`
links a leave record to an employee's `ID`; `LeaveID` uniquely identifies a
request. The script counts approved annual leave days and calculates each
employee's remaining annual leave balance. Try grouping employees to
calculate the total or average salary for each department.

The separate `data/Expenses.csv` file contains expenses with categories such
as Groceries, Transport, Bills, and Healthcare. `EmployeeID` links each
transaction to an employee's `ID`; `ExpenseID` uniquely identifies a
transaction. The script groups expenses by employee before subtracting them
from salary, so employees with multiple expenses get the correct total.
Try using pandas to:

- Calculate the total spending for each category.
- Find the category with the highest total.
- Filter expenses by category.
- Compare category totals against a budget you choose.
