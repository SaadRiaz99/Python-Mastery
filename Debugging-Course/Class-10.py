numbers = [1, 2, 3]
double = lambda number: number * 2

# print([double(number) for number in numbers])  # [2, 4, 6]
# print([double(number) for number in numbers])  # [2, 4, 6]

x = [10, 20, 30]
scores = (n for n in x)
total_1 = sum(scores)
total_2 = sum(scores)
# print(total_1, total_2)


# Day10 Test
nums = [1, 2, 3, 4, 5, 6]
evens = (n for n in nums if n % 2 == 0) 
odds = (n for n in nums if n % 2 != 0) 

# Trap 1: Mutating list while iterating
for n in nums:
    if n % 2 == 0:
        nums.remove(n)

# Trap 2: Consuming generator twice
first_pass = list(evens)
second_pass = list(odds)

print("nums:", nums)
print("first_pass:", first_pass)
print("second_pass:", second_pass)