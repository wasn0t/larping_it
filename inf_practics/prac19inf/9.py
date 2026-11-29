a = float(input())
b = float(input())
c = float(input())

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    if a == b == c:
        t = "равносторонний"
    elif a == b or a == c or b == c:
        t = "равнобедренный"
    else:
        t = "разносторонний"
    mx = max(a, b, c)
    if 10 <= mx <= 50:
        res = "принадлежит [10; 50]"
    else:
        res = "не принадлежит [10; 50]"
    print(f"Тип: {t}, макс. сторона: {res}")
else:
    print("Треугольник не существует")
