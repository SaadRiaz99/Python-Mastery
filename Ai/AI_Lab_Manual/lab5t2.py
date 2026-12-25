"""Lab 5, Task 2: Check if two sets have elements in common and display them."""

set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

common = set1.intersection(set2)
if common:
    print("Common elements:", common)
else:
    print("No common elements")
