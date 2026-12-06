#1
a, b = map(int, input().split())
print(f"сумма: {a+b}, разность: {a-b} , произведение: {a*b}, среднее арифметическое:{(a+b)/2}")
#2
x = float(input())
if x > 0: print(x)
else: print(-x)
#3
n = int(input())
for i in range(1, n+1):
    for j in range(i,n+1):
        print((i, j))
#4 
#  точное число выводимых пар (n+1)*n/2
#  поэтому алгоритм имеет асимптотику O(n) = n*(n+1)/2