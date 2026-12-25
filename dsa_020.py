def bubble_sort(arr: list) -> list:
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr

print(bubble_sort([5, 1, 4, 2]))  # Output: [1, 2, 4, 5]