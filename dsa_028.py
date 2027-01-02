def right_rotate_by_one(arr: list) -> list:
    n = len(arr)
    if n <= 1:
        return arr

    temp = arr[n - 1]

    for i in range(n - 1, 0, -1):
        arr[i] = arr[i - 1]

    arr[0] = temp
    return arr

print(right_rotate_by_one([10, 20, 30, 40, 50]))
# Output: [50, 10, 20, 30, 40]