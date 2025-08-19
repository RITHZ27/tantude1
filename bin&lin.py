def binary_search(arr, target):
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

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

sorted_list = [2, 5, 8, 12, 16, 23, 38, 56, 72]
print(f"Binary search result: {binary_search(sorted_list, 23)}")
print(f"Linear search result: {linear_search(sorted_list, 16)}")