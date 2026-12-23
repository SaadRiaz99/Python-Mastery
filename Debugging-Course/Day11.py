# actions = []
# y :list= [10, 20, 30]
# for x in y:
#     actions.append(lambda: y | y*2)
# y = 10
# x = 99
# print([fn() for fn in actions])  # [99, 99, 99]

# #
# actions = [lambda val=x: val for x in [10, 20, 30]]
# print([fn() for fn in actions])  # [10, 20, 30]

callbacks = []
for factor in [1, 2 , 3]:
    callbacks.append(lambda n, f = factor : n*f)

print([fn(5) for fn in callbacks])  # [30, 30, 30]  <- Not a trap!

def make_multiplier(factor: int):
    return lambda n: n * factor

callbacks = [make_multiplier(f) for f in [1, 2, 3]]
print([fn(5) for fn in callbacks])  # [5, 10, 15]

print("All tests passed!")