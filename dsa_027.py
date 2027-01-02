def remove_duplicates(arr: list) -> int:
    if len(arr) == 0:
        return 0

    i = 0

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return i + 1

nums = [1, 1, 2, 2, 3]
k = remove_duplicates(nums)
print("Unique count:", k)          # Output: 3
print("Unique elements:", nums[:k]) # Output: [1, 2, 3]