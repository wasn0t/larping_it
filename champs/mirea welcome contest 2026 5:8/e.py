t = int(input())
for _ in range(t):
    
 
    print('0', end = " ")
 
    n = int(input())
        
    a = sorted(list(map(int, input().split())))
    
    prefix = [0]*n
    prefix[0] = a[0]
    for i in range(1,n):
        prefix[i] = (prefix[i-1]+a[i])
    
 
    for i in range(2, n+1):
        skidka = n//i
        print(prefix[n-skidka-1], end = " ")
    print("")