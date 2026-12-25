"""Lab 4, Task 1: Take input from the user (list elements)."""

my_list = []
n = int(input("Enter number of elements: "))
for i in range(n):
    num = int(input("Enter element: "))
    my_list.append(num)
print("List:", my_list)
