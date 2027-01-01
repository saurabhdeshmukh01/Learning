# def bubble_sort(arr):
#     n = len(arr)

#     for i in range(n - 1):
#         swapped = False

#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swapped = True

#         if not swapped:
#             break

#     return arr


# arr = [5, 3, 8, 4, 2]
# print("Sorted Array:", bubble_sort(arr))

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + mid + quick_sort(right)


arr = [8, 3, 1, 7, 0, 10, 2]

print("Sorted Array:", quick_sort(arr))