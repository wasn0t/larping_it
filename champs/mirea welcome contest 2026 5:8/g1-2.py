t = int(input())
# 1 - левая 0 -правая
def f(start, res, pos):
    global r
    global l
    global n
    global k
    global sl
    global sr
    global ans
    
    if start == 0:
        
        if pos == n:
            ans+=res%998244353
            return None
            
        else: 
            for i in range(1, k+1):
                if pos+i <= n:
                    if sl[pos+i] == 0:
                        f(abs(start-1), (res + (l-r)**2 + (i)**2)%998244353, pos + i)
 
                    else:
                        continue
                        
                else:
                    continue
    if start == 1:
        
        if pos == n:
            ans+=res%998244353
            return None
        else: 
            for i in range(1, k+1):
                if pos + i <= n:
                    if sr[pos+i] == 0:
                        f(abs(start-1), (res + (l-r)**2 + (i)**2)%998244353, pos + i)
                    else:
                        continue
                else:
                    continue
 
 
 
 
for _ in range(t):
    ans = 0
    
    l,r,n,k = map(int, input().split())
    sl = [int(i) for i in input()]
    sr = [int(i) for i in input()]
    if sl[0] == 0:
        f(1,0,0)
    if sr[0] == 0:
        f(0,0,0)
    
    print(ans%998244353)