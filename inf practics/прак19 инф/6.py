s = int(input())
if s < 1000:
    d = 300
elif s < 3000:
    d = 150
else:
    d = 0
total = s + d
print(f"Доставка: {d} руб., итого: {total} руб.")
