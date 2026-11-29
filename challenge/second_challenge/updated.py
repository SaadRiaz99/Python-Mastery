from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent / "data" / "Employe.csv"
expenses_file = Path(__file__).parent / "data" / "Expenses.csv"
df = pd.read_csv(data_file)
dfexp = pd.read_csv(expenses_file)

increase_percent = {
    "Ali": 0.50,
    "Ahmed": 0.03,
    "Usman": 0.40,
    "Sara": 0.003,
}

employee_increases = df["Name"].map(increase_percent).fillna(0)
df["Salary"] = (df["Salary"] * (1 + employee_increases)).round(2)

expenses_by_employee = dfexp.groupby("EmployeeID")["Amount"].sum()
df["Expenses"] = df["ID"].map(expenses_by_employee).fillna(0)
df["Salary After Expenses"] = df["Salary"] - df["Expenses"]

print(df[["Name", "Salary", "Expenses", "Salary After Expenses"]].to_string(index=False))