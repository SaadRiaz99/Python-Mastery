"""Lab 5, Task 4: Remove items 10, 20, 30 from the set at once."""

set1 = {10, 20, 30, 40, 50}
set1.difference_update({10, 20, 30})
print("Updated Set:", set1)
