def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


# Sorted list of roll numbers
roll_nos = [101, 105, 112, 118, 124, 130, 142, 150]

key = 130
pos = binary_search(roll_nos, key)

if pos != -1:
    print(f"Roll no {key} found at index {pos}")
else:
    print(f"Roll no {key} not found")