print("Saad Bin Riaz")

import numpy as np
import pandas as pd



df = pd.read_csv("data/Employe.csv")

#print(df.head())

increase_percent = {
    "Ali": 0.50,
    "Ahmed": 0.03,
    "Usman": 0.40,
    "Sara": 0.003,
}

# employee_increases = df["Name"].map(increase_percent).fillna(0)
# df["Salary"] = df["Salary"] * (1 + employee_increases)
# print(df)
employee_increases = df["Name"].map(increase_percent).fillna(0)

df["Salary"] = df["Salary"] * (1 + employee_increases)


df["Salary"] = df["Salary"].round(2)
df["Salary"] = df["Salary"].mean()
print(df)