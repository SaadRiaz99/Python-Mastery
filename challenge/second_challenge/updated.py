from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent / "data" / "Employe.csv"
df = pd.read_csv(data_file)

increase_percent = {
    "Ali": 0.50,
    "Ahmed": 0.03,
    "Usman": 0.40,
    "Sara": 0.003,
}

employee_increases = df["Name"].map(increase_percent).fillna(0)
df["Salary"] = (df["Salary"] * (1 + employee_increases)).round(2)

decrement_amounts = {
    "Usman": 40000,
    "Sara": 1000,
    "Ali": 2000,
}
employee_decrements = df["Name"].map(decrement_amounts).fillna(0)
df["Salary"] = df["Salary"] - employee_decrements
df["Average Salary"] = df["Salary"].mean()

print(df.to_string(index=False))