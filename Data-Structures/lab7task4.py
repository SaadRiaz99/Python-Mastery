

def find_min(arr, low, high):

    if low == high:
        print("Minimum element:", arr[low])
        return arr[low]

    mid = (low + high) // 2

    print("Splitting:", arr[low:high+1])

    left = find_min(arr, low, mid)
    right = find_min(arr, mid + 1, high)

    result = min(left, right)

    print("Combining:", left, "and", right,
          "=", result)

    return result


def sum_list(arr, low, high):

    if low == high:
        print("Single element:", arr[low])
        return arr[low]

    mid = (low + high) // 2

    print("Splitting:", arr[low:high+1])

    left = sum_list(arr, low, mid)
    right = sum_list(arr, mid + 1, high)

    result = left + right

    print("Combining:", left, "+", right,
          "=", result)

    return result


# Testing
arr = [12, 5, 8, 20, 3, 15, 7, 10]

print("Original List:", arr)

print("\nFinding Minimum:")
minimum = find_min(arr, 0, len(arr) - 1)
print("Final Minimum:", minimum)

print("\nFinding Sum:")
total = sum_list(arr, 0, len(arr) - 1)
print("Final Sum:", total)