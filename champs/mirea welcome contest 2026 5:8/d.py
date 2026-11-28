import math
t = int(input())
    

for _ in range(t):
    res = {}
        
    n = int(input())
    for shelf in range(n):
        p = list(map(int, input().split()))
        for num in p[1:]:
            if num not in res.keys():
                res[num] = 1
            else:
                   res[num] += 1
        
    ans = 1
        
    for i in res.values():
        ans*=math.factorial(i)%998244353
        ans%=998244353
    print(ans, end = "\n")

