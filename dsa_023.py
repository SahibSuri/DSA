def quick_sort(arr: list, low: int, high: int) -> None:
    if low < high:
        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)
def partition(arr: list, low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

nums = [10, 80, 30, 90, 40]
quick_sort(nums, 0, len(nums) - 1)
print(nums)  # Output: [10, 30, 40, 80, 90]