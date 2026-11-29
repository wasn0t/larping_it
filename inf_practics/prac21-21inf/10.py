import time
import random

def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def bubble_sort_opt(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

for n in (500, 1000, 2000):
    sorted_arr = list(range(n))
    reversed_arr = list(range(n, 0, -1))
    random_arr = [random.randint(1, 1000) for _ in range(n)]
    duplicates_arr = [random.choice((1, 2, 3, 4, 5)) for _ in range(n)]

    datasets = (
        ("Упорядоченный", sorted_arr),
        ("Обратный порядок", reversed_arr),
        ("Случайный", random_arr),
        ("Много повторов", duplicates_arr)
    )

    print(f"Размер n = {n}")
    for name, data in datasets:
        t1 = time.perf_counter()
        insertion_sort(data)
        t2 = time.perf_counter()

        t3 = time.perf_counter()
        bubble_sort_opt(data)
        t4 = time.perf_counter()

        print(f"{name}: вставки = {t2 - t1:.6f} сек | пузырёк = {t4 - t3:.6f} сек")
