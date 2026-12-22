
names = ["Ali", "Saad", "Ahmed", "Zara", "Bilal", "Rani"]

n = len(names)

print("Original list:", names)

for i in range(n - 1):
    min_index = i

    for j in range(i + 1, n):
        if names[j] < names[min_index]:
            min_index = j

    names[i], names[min_index] = names[min_index], names[i]

    print("Pass", i + 1, ":", names)

print("Final sorted list:", names)