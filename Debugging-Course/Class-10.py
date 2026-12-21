list = [1, 2, 3]
x: (lambda x: x * 2 for x in list)
print(list(x))  # [2, 4, 6]
print(list(x))  # []  <- Exhausted!