def bubble_sort(arr):
    steps = []
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps.append((arr[:], j, j + 1, "compare"))
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                steps.append((arr[:], j, j + 1, "swap"))

        if not swapped:
            break

    steps.append((arr[:], None, None, "done"))
    return steps


def insertion_sort(arr):
    steps = []
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0:
            steps.append((arr[:], j, j + 1, "compare"))
            if arr[j] <= key:
                break
            arr[j + 1] = arr[j]
            steps.append((arr[:], j, j + 1, "shift"))
            j -= 1
        if arr[j + 1] != key:
            arr[j + 1] = key
            steps.append((arr[:], j + 1, i, "shift"))

    steps.append((arr[:], None, None, "done"))
    return steps


def selection_sort(arr):
    steps = []
    n = len(arr)

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            steps.append((arr[:], min_index, j, "compare"))
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            steps.append((arr[:], i, min_index, "swap"))

    steps.append((arr[:], None, None, "done"))
    return steps
