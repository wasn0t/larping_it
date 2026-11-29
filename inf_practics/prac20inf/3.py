a, b = map(int, input().split())
if a <= b:
    s = 0
    for i in range(a, b + 1):
        if i % 2 == 0:
            s = s + i
    print(s)
else:
    print("Ошибка: a > b")
