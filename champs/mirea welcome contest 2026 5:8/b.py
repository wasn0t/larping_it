t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
    temp = s.count("1")
    if s[0] == '0':
        print(-1)
        continue
    i = 0
    while i < n:
        
        if i == 0:
            print(temp, end = ' ')
 
        elif s[i] == '1':
            
            temp-=1
            print(f"{temp} ", end = '')
        else:
            print(f"{temp} ", end = '')
        i+=1
    print("")