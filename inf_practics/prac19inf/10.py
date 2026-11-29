a = int(input())
b = int(input())

if a == b:
    print("Обмен не требуется")
else:
    orig_a = a
    orig_b = b
    a = a + b
    b = a - b
    a = a - b
    if a == orig_b and b == orig_a:
        print(f"a = {a}, b = {b}; обмен выполнен")
    else:
        print(f"a = {a}, b = {b}; ошибка обмена")
