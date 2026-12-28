def find_largest(arr: list) -> int:
    if len(arr) == 0:
        return None

    largest = arr[0]

    for i in range(1, len(arr)):
        if arr[i] > largest:
            largest = arr[i]

    return largest

print(find_largest([3, 7, 2, 9, 5]))  # Output: 9