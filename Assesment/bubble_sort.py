def Bubble_Sort(arr):
    n = len(arr)
    # Create a copy so the original list isn't mutated unexpectedly
    arr = arr.copy()

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap if the element found is greater than the next element
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # Stop early if no swaps occurred in this pass
        if not swapped:
            break
    return arr


def Binary_Search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid  # Element found, return its index
        elif arr[mid] < target:
            low = mid + 1  # Search the right half
        else:
            high = mid - 1  # Search the left half

    return -1  # Element not found


# Accept array elements from the user
user_input = input("Enter array elements separated by spaces: ")
arr = list(map(int, user_input.split()))

# a. Sort using Bubble_Sort
sorted_arr = Bubble_Sort(arr)
print("Original array:", arr)
print("Sorted array (Bubble Sort):", sorted_arr)

# b. Search using Binary_Search (requires a sorted array)
target = int(input("Enter the element to search for: "))
result_index = Binary_Search(sorted_arr, target)

if result_index != -1:
    print(f"Element {target} found at index {result_index} in the sorted array.")
else:
    print(f"Element {target} not found in the array.")