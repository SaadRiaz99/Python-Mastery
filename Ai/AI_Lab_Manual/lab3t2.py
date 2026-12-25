"""Lab 3, Task 2: Add odd numbers from 1 to 10."""

total = 0
for num in range(1, 11):
    if num % 2 != 0:
        total += num
print("Sum of odd numbers:", total)
