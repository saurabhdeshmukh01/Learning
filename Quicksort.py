def partition(arr, low, high):
    pivot = arr[high]  # Taking last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot at its exact sorted position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)   # Left side of pivot
        quick_sort(arr, pi + 1, high)  # Right side of pivot


nums = [35, 12, 48, 7, 29, 19, 41]
print("Before:", nums)

quick_sort(nums, 0, len(nums) - 1)
print("After :", nums)
