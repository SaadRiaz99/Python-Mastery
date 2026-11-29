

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
df["Average Salary"] = df["Salary"].mean()
decreament_salary = {
    "Usman": 40000,
    "Sara": 1000,
    "Ali": 2000,
    
}
df.loc[df["Name"] == "Usman", "Salary"] -= 40000
print(df)