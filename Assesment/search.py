def binary_search_iter(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Example
arr = [10, 20, 30, 40, 50]
target = 30

result = binary_search_iter(arr, target)

print("Element found at index:", result)