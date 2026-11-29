def solve1(minutes):
    return f"{'0'*(2-len(str(minutes%(24*60) // 60))) + str(minutes%(24*60) // 60)}:{'0'*(2-len(str(minutes%(24*60) % 60))) + str(minutes%(24*60) % 60)}"
data1 = (0, 59, 60, 1439, 1440, 1500)
print(f"1) {[solve1(i) for i in data1]}")

def solve2(n,k):
    return f"Коробок: {(n-1)//k+1}, в последней коробке: {(n%k)}"
data2 = ((23,5),(24,5),(25,5),(13,3))
print(f"2) {[solve2(i[0], i[1]) for i in data2]}")

def solve3(a, b):
    x, y = a, b
    x = x + y
    y = x - y
    x = x - y
    m, n = b, a
    return f"Арифметика: {x} {y}, Множественное: {m} {n}"
data3 = [(10, 25), (-5, 10), (7, 7)]
print(f"3) {[solve3(i[0], i[1]) for i in data3]}")

def solve4(seconds):
    t = seconds % 60
    if t < 30:
        return f"Зелёный, до переключения: {30 - t} сек."
    elif t < 35:
        return f"Жёлтый, до переключения: {35 - t} сек."
    else:
        return f"Красный, до переключения: {60 - t} сек."
data4 = [32, 0, 29, 30, 34, 35, 59, 60]
print(f"4) {[solve4(i) for i in data4]}")

def solve5(n):
    return (n % 10) * 100 + ((n // 10) % 10) * 10 + (n // 100)
data5 = [123, 450, 708, 900]
print(f"5) {[solve5(i) for i in data5]}")

def solve6(n):
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return days[n % 7]
data6 = [0, 1, 7, 10, 100, 1000]
print(f"6) {[solve6(i) for i in data6]}")

def solve7(n):
    c10 = n // 10
    rem = n % 10
    c5 = rem // 5
    rem = rem % 5
    c2 = rem // 2
    c1 = rem % 2
    total = c10 + c5 + c2 + c1
    parts = []
    if c10 > 0: parts.append(f"10×{c10}")
    if c5 > 0: parts.append(f"5×{c5}")
    if c2 > 0: parts.append(f"2×{c2}")
    if c1 > 0: parts.append(f"1×{c1}")
    return f"{total} монет: {', '.join(parts)}"
data7 = [28, 1, 2, 5, 10, 37, 99]
print(f"7) {[solve7(i) for i in data7]}")

def solve8():
    return 36
print(f"8) {solve8()}")

def solve9(n, target):
    seq_attempts = target
    low, high = 1, n
    bin_attempts = 0
    while low <= high:
        bin_attempts += 1
        mid = (low + high) // 2
        if mid == target:
            break
        elif mid < target:
            low = mid + 1
        else:
            high = mid - 1
    return f"Последовательный поиск: {seq_attempts} попытки; бинарный поиск: {bin_attempts} попыток"
data9 = [(10, 7), (100, 73), (1000, 500), (10000, 9999)]
print(f"9) {[solve9(i[0], i[1]) for i in data9]}")

def solve10(n):
    best_count = 10**9
    best_combo = None
    
    max_500 = n // 500
    for c500 in range(max_500, -1, -1):
        rem1 = n - c500 * 500
        if rem1 < 0: continue
        
        max_300 = rem1 // 300
        for c300 in range(max_300, -1, -1):
            rem2 = rem1 - c300 * 300
            if rem2 < 0: continue
            
            if rem2 % 200 == 0:
                c200 = rem2 // 200
                total = c500 + c300 + c200
                if total < best_count:
                    best_count = total
                    best_combo = (c500, c300, c200)
    
    if best_combo:
        c500, c300, c200 = best_combo
        return f"{best_count} купюры: 500×{c500}, 300×{c300}, 200×{c200}"
    else:
        return "Невозможно выдать сумму"

data10 = [300, 400, 600, 800, 1100, 1300]
print(f"10) {[solve10(i) for i in data10]}")