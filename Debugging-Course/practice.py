from abc import ABC, abstractmethod
import pandas as pd
import numpy as np


raw_data = {
    "Employee": [
        {"name": "Alice", "employee_id": 1 , "Salary": float(50000.0)},
        {"name": "Bob", "employee_id": 2, "Salary": float(75000.0)},
        {"name": "Charlie", "employee_id": 3, "Salary": float(25000.0)},
    ],
    "Manager": [
        {"name": "David", "department": "Sales", "Salary": float(80000.0)},
        {"name": "Eve", "department": "Marketing", "Salary": float(85000.0)},
        {"name": "Frank", "department": "Finance", "Salary": float(88000.0)},
    ],
    "Owner": [
        {"name": "Saad", "owner_id": 1, "Salary": float(400000.0)},
        {"name": "Hannah", "owner_id": 2, "Salary": float(500000.0)},
        {"name": "Sarah", "owner_id": 3, "Salary": float(200000.0)},
    ]   

}
bonus_salary_employee = df_employee["Salary"].iloc[0] * 1.1
# bonus_data = {
#     Employee["Salary"]: 5000.0,:


df_employee = pd.DataFrame(raw_data["Employee"])
df_manager = pd.DataFrame(raw_data["Manager"])
df_owner = pd.DataFrame(raw_data["Owner"])
# print(pd.DataFrame(raw_data["Employee"]))
print(pd.DataFrame(raw_data["Owner"]))
# print(pd.DataFrame(raw_data["Employee"]))\
breakpoint()
class Owner(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def get_owner_info(self) -> str:
        pass
class Employee(Owner):
    def __init__(self, name: str, employee_id: int):
        super().__init__(name)
        self.employee_id = employee_id

    def get_owner_info(self) -> str:
        return f"Employee Name: {self.name}, Employee ID: {self.employee_id}"


class Manager(Owner , Employee):
    def __init__(self, name: str, department: str):
        super().__init__(name)
        self.department = department

    def get_owner_info(self) -> str:
        return f"Manager Name: {self.name}, Department: {self.department}"


class SalaryCalculator:
    def calculate_salary(self , owner: Owner ) ->float:
        salary = 0.0
        if isinstance(owner, Employee):
            salary = 50000.0  # Base salary for employees
        elif isinstance(owner, Manager):
            salary = 80000.0  # Base salary for managers
        return salary
class BonusCalculator(SalaryCalculator , df_owner , df_manager , df_employee):
    def __init__(self, df_owner, df_manager, df_employee):
        self.df_owner = df_owner
        self.df_manager = df_manager
        self.df_employee = df_employee

    def calculate_salary(self, owner_df , employee_df: pd.DataFrame) -> float:
        base_salary = super().calculate_salary(owner_df)
        bonus = 0.0
        if isinstance(owner, Employee):
            bonus = 5000.0  # Bonus for employees
        elif isinstance(owner, Manager):
            bonus = 10000.0  # Bonus for managers
        return base_salary + bonus
    
