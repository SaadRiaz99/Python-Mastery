"""Lab 3, Task 3: Get the Fibonacci series between 0 and 50."""

a, b = 0, 1
while a < 50:
    print(a)
    a, b = b, a + b
