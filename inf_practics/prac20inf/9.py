n = int(input())
a = []
for i in range(n):
    x = float(input())
    a.append(x)

count = 0
for i in range(n - 1):
    for j in range(i + 1, n):
        if a[i] == a[j]:
            count = count + 1

print(count)
