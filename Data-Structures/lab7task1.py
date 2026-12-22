
def selection_sort_desc(arr):
    n = len(arr)

    for i in range(n):
        max_index = i

        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr


# Testing with 6 numbers
numbers = [25, 10, 45, 5, 30, 15]

print("Original list:", numbers)
print("Descending order:", selection_sort_desc(numbers))