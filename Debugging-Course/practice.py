from abc import ABC, abstractmethod

import pandas as pd


raw_data = {
    "Employee": [
        {"name": "Alice", "employee_id": 1, "Salary": 50000.0},
        {"name": "Bob", "employee_id": 2, "Salary": 75000.0},
        {"name": "Charlie", "employee_id": 3, "Salary": 25000.0},
    ],
    "Manager": [
        {"name": "David", "department": "Sales", "Salary": 80000.0},
        {"name": "Eve", "department": "Marketing", "Salary": 85000.0},
        {"name": "Frank", "department": "Finance", "Salary": 88000.0},
    ],
    "Owner": [
        {"name": "Saad", "owner_id": 1, "Salary": 400000.0},
        {"name": "Hannah", "owner_id": 2, "Salary": 500000.0},
        {"name": "Sarah", "owner_id": 3, "Salary": 200000.0},
    ],
}

BONUS_RATES = {
    "Employee": 0.10,
    "Manager": 0.15,
    "Owner": 0.20,
}


def add_salary_increment(dataframe: pd.DataFrame, bonus_rate: float) -> pd.DataFrame:
    result = dataframe.copy()
    result["Increment"] = result["Salary"] * bonus_rate
    result["Salary_With_Bonus"] = result["Salary"] + result["Increment"]
    return result


df_employee = add_salary_increment(pd.DataFrame(raw_data["Employee"]), BONUS_RATES["Employee"])
df_manager = add_salary_increment(pd.DataFrame(raw_data["Manager"]), BONUS_RATES["Manager"])
df_owner = add_salary_increment(pd.DataFrame(raw_data["Owner"]), BONUS_RATES["Owner"])


class Owner(ABC):
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    @abstractmethod
    def get_owner_info(self) -> str:
        pass


class Employee(Owner):
    def __init__(self, name: str, employee_id: int, salary: float):
        super().__init__(name, salary)
        self.employee_id = employee_id

    def get_owner_info(self) -> str:
        return f"Employee Name: {self.name}, Employee ID: {self.employee_id}"


class Manager(Employee):
    def __init__(self, name: str, employee_id: int, department: str, salary: float):
        super().__init__(name, employee_id, salary)
        self.department = department

    def get_owner_info(self) -> str:
        return f"Manager Name: {self.name}, Department: {self.department}"


class SalaryCalculator:
    def calculate_salary(self, salary: float, bonus_rate: float) -> float:
        increment = salary * bonus_rate
        return round(salary + increment, 2)


class BonusCalculator(SalaryCalculator):
    def calculate_salary(self, salary: float, role: str) -> float:
        return super().calculate_salary(salary, BONUS_RATES[role])


if __name__ == "__main__":
    print("Employees:")
    print(df_employee)
    print("\nManagers:")
    print(df_manager)
    print("\nOwners:")
    print(df_owner)
