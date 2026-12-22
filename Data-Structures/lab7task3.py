
names = ["Ali", "Saad", "Ahmed", "Zara", "Bilal", "Rani"]
marks = [78, 95, 85, 67, 90]

n = len(marks)

# Selection Sort (highest marks first)
for i in range(n - 1):
    max_index = i

    for j in range(i + 1, n):
        if marks[j] > marks[max_index]:
            max_index = j

    marks[i], marks[max_index] = marks[max_index], marks[i]
    names[i], names[max_index] = names[max_index], names[i]

# Print merit list
print("MERIT LIST")
print("-------------------------")

for i in range(n):
    print(i + 1, names[i], marks[i])