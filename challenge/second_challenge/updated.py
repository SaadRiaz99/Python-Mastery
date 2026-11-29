from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent / "data" / "Employe.csv"
expenses_file = Path(__file__).parent / "data" / "Expenses.csv"
leaves_file = Path(__file__).parent / "data" / "Leaves.csv"
df = pd.read_csv(data_file)
dfexp = pd.read_csv(expenses_file)
dfleaves = pd.read_csv(leaves_file)
##Salary After Increment
df["Salary After Increment"] = (
    df["Salary"] * (1 + df["AnnualIncrementPercent"] / 100)
).round(2)

##Expenses and Salary After Expenses
expenses_by_employee = dfexp.groupby("EmployeeID")["Amount"].sum()
df["Expenses"] = df["ID"].map(expenses_by_employee).fillna(0).astype(int)
df["Salary After Expenses"] = df["Salary After Increment"] - df["Expenses"]

approved_annual_leaves = dfleaves[
    (dfleaves["LeaveType"] == "Annual") & (dfleaves["Status"] == "Approved")
]
annual_leaves_by_employee = approved_annual_leaves.groupby("EmployeeID")["Days"].sum()
df["AnnualLeavesTaken"] = (
    df["ID"].map(annual_leaves_by_employee).fillna(0).astype(int)
)
df["AnnualLeaveBalance"] = df["AnnualLeaveAllowance"] - df["AnnualLeavesTaken"]

columns_to_display = [
    "Name",
    "Salary",
    "AnnualIncrementPercent",
    "Salary After Increment",
    "Expenses",
    "Salary After Expenses",
    "AnnualLeaveAllowance",
    "AnnualLeavesTaken",
    "AnnualLeaveBalance",
]
# print(df[columns_to_display].to_string(index=False))

saves = df.to_csv(Path(__file__).parent / "data" / "Employe_updated.csv", index=False)