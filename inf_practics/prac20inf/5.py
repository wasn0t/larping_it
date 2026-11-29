n = int(input())
if n <= 1:
    print("Не является простым")
else:
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
    if is_prime:
        print("Простое число")
    else:
        print("Не является простым")
