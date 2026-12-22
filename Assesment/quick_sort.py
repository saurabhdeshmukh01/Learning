def quick_sort(arr):
    # Base case: arrays with 0 or 1 element are already sorted
    if len(arr) <= 1:
        return arr

    # Choose the middle element as pivot
    pivot = arr[len(arr) // 2]

    # Partition the array into three lists
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort left and right partitions and combine
    return quick_sort(left) + middle + quick_sort(right)


# Accept array elements from the user
user_input = input("Enter array elements separated by spaces: ")
arr = list(map(int, user_input.split()))

sorted_arr = quick_sort(arr)

print("Original array:", arr)
print("Sorted array:  ", sorted_arr)