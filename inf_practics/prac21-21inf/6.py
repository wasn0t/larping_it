import time
import random

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

sizes = [500, 1000, 2000, 4000]
for n in sizes:
    arr = [random.randint(1, 10000) for _ in range(n)]
    start = time.perf_counter()
    bubble_sort(arr)
    end = time.perf_counter()
    print(f"n = {n}: {end - start:.6f} сек")

#O(n^2) квадратичная (примерно)