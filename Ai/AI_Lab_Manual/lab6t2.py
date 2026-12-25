"""Lab 6, Task 2: Sort a tuple by its float element."""

my_tuple = [("B", 1.2), ("A", 2.5), ("C", 3.5)]
sorted_tuple = tuple(sorted(my_tuple, key=lambda x: x[1]))
print("Sorted Tuple:", sorted_tuple)
