import time

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

sizes = [10000, 50000, 100000, 500000, 1000000]
for n in sizes:
    arr = list(range(n))
    start = time.perf_counter()
    linear_search(arr, -1)
    end = time.perf_counter()
    print(f"n = {n}: {end - start:.6f} сек")

#O(n) линейная (примерно)