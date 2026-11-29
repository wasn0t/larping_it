a = float(input())
b = float(input())
c = float(input())
avg = (a + b + c) / 3
mn = min(a, b, c)
mx = max(a, b, c)
if mn <= avg <= mx:
    print(f"Среднее: {avg}, проверка: пройдена")
else:
    print(f"Среднее: {avg}, проверка: не пройдена")
