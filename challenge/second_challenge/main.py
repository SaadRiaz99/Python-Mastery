from payroll import calculate_payroll, load_data, summarize_expenses


def display_menu():
    print("\n========== EMPLOYEE PORTAL ==========")
    print("1. View payroll")
    print("2. View expense totals by category")
    print("3. View annual leave balances")
    print("4. Exit")


def main():
    employees, expenses, leaves = load_data()
    payroll = calculate_payroll(employees, expenses, leaves)
    expense_totals = summarize_expenses(expenses)

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            columns = [
                "ID",
                "Name",
                "Department",
                "Salary",
                "AnnualIncrementPercent",
                "Salary After Increment",
                "Expenses",
                "Salary After Expenses",
            ]
            print(payroll[columns].to_string(index=False))
        elif choice == "2":
            print(expense_totals.to_string())
        elif choice == "3":
            columns = [
                "ID",
                "Name",
                "AnnualLeaveAllowance",
                "AnnualLeavesTaken",
                "AnnualLeaveBalance",
            ]
            print(payroll[columns].to_string(index=False))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
