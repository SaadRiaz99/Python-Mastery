"""Lab 6, Task 3: Sort a dictionary (ascending and descending) by value."""

my_dict = {"Apple": 50, "Banana": 20, "Mango": 40}

ascending = dict(sorted(my_dict.items(), key=lambda x: x[1]))
descending = dict(sorted(my_dict.items(), key=lambda x: x[1], reverse=True))

print("Ascending:", ascending)
print("Descending:", descending)
