numbers = [1, 2, 3]
double = lambda number: number * 2

print([double(number) for number in numbers])  # [2, 4, 6]
print([double(number) for number in numbers])  # [2, 4, 6]

x = [10, 20, 30]
scores = (n for n in x)
total_1 = sum(scores)
total_2 = sum(scores)
print(total_1, total_2)
