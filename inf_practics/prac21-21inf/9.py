import time

def linear_search(arr, target):
    ops = 0
    for i in range(len(arr)):
        ops += 1
        if arr[i] == target:
            return i, ops
    return -1, ops

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    ops = 0
    while left <= right:
        ops += 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid, ops
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, ops

sizes = [100, 10000, 1000000, 10000000]
for n in sizes:
    arr = list(range(n))
    target = -1

    t1 = time.perf_counter()
    _, ops_lin = linear_search(arr, target)
    t2 = time.perf_counter()

    t3 = time.perf_counter()
    _, ops_bin = binary_search(arr, target)
    t4 = time.perf_counter()

    print(f"n = {n}")
    print(f"  Линейный: {t2 - t1:.6f} сек | проверок: {ops_lin}")
    print(f"  Бинарный: {t4 - t3:.6f} сек | проверок: {ops_bin}")

