t = int(input())
 
def f(x): return abs(int(x))
 
for _ in range(t):
    n = int(input())
    a = map(f, input().split())
    print(*a)