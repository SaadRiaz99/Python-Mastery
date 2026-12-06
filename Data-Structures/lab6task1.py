
from collections import deque

queue = deque()
token_number = 1

while True:
    print("\n===== BANK TOKEN SYSTEM =====")
    print("1. Get Token")
    print("2. Serve Next Customer")
    print("3. Show Waiting Customers")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter customer name: ")

        customer = {
            "token": token_number,
            "name": name
        }

        queue.append(customer)

        print(f"Your token number is: {token_number}")
        token_number += 1

    elif choice == "2":
        if len(queue) == 0:
            print("No customers waiting!")
        else:
            customer = queue.popleft()
            print(
                f"Serving Token {customer['token']}: "
                f"{customer['name']}"
            )

    elif choice == "3":
        if len(queue) == 0:
            print("No waiting customers.")
        else:
            print("\nWaiting Customers:")

            for customer in queue:
                print(
                    f"Token: {customer['token']} "
                    f"| Name: {customer['name']}"
                )

    elif choice == "4":
        print("Thank you for using the Bank System!")
        break

    else:
        print("Invalid choice! Try again.")
