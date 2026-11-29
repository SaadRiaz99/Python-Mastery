from pathlib import Path

import pandas as pd


DATA_DIRECTORY = Path(__file__).parent / "data"


def load_data():
    employees = pd.read_csv(DATA_DIRECTORY / "Employe.csv")
    expenses = pd.read_csv(DATA_DIRECTORY / "Expenses.csv")
    leaves = pd.read_csv(DATA_DIRECTORY / "Leaves.csv")
    return employees, expenses, leaves


def calculate_payroll(employees, expenses, leaves):
    results = employees.copy()

    results["Salary After Increment"] = (
        results["Salary"] * (1 + results["AnnualIncrementPercent"] / 100)
    ).round(2)

    expenses_by_employee = expenses.groupby("EmployeeID")["Amount"].sum()
    results["Expenses"] = (
        results["ID"].map(expenses_by_employee).fillna(0).astype(int)
    )
    results["Salary After Expenses"] = (
        results["Salary After Increment"] - results["Expenses"]
    )

    approved_annual_leaves = leaves[
        (leaves["LeaveType"] == "Annual") & (leaves["Status"] == "Approved")
    ]
    annual_leaves_by_employee = approved_annual_leaves.groupby("EmployeeID")[
        "Days"
    ].sum()
    results["AnnualLeavesTaken"] = (
        results["ID"].map(annual_leaves_by_employee).fillna(0).astype(int)
    )
    results["AnnualLeaveBalance"] = (
        results["AnnualLeaveAllowance"] - results["AnnualLeavesTaken"]
    )

    return results


def summarize_expenses(expenses):
    return expenses.groupby("Category")["Amount"].sum()
