def is_sorted(arr: list) -> bool:
    n = len(arr)

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True

print(is_sorted([1, 2, 2, 5, 8]))  # Output: True
print(is_sorted([1, 4, 3, 5, 8]))  # Output: False