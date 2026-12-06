from math import ceil
t = int(input())
while t:
    n = int(input())
    a = list(map(int, input().split()))
    prefix = []
    prefix[0] = a[0]
    for i in range(1, n):
        prefix[i] = prefix[i-1]+a[i]
    
    t-=1
