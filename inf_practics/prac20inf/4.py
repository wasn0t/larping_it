n = int(input())
a = []
for i in range(n):
    x = float(input())
    a.append(x)

mx = a[0]
idx = 1
for i in range(1, n):
    if a[i] > mx:
        mx = a[i]
        idx = i + 1

print("Максимум:", mx, "номер:", idx)
