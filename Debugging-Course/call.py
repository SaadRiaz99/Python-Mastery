# def step_b(x):
#     return x * 2

# def step_a(n):
#     return step_b(n + 5)

# def run():
#     return step_a(10)

# print(run())


# count = 10

# def increment(count : int = 10):
#     count += 1   # Python treats `count` as local here -> UnboundLocalError!
#     return count

# print(increment(count))

# def countdown(n):
#     print(n)
#     if n <= 0:
#         return
#     return countdown(n - 1)  # Base case missing: `if n <= 0: return`


# print(countdown(5))

# # Day 5 Thrill
# def fact(n):
#     if n == 0:
#         return 1
#     return n * fact(n - 1)
#     # print(f"fact({n}) = {a}")
#     # return a
# print(fact(5))


multiplier = 3

def scale(value , multiplier :int = 7):
    multiplier = multiplier * 2
    return value * multiplier

# print(scale(10))
print(multiplier)
print(scale(10 , 5))
print(multiplier)