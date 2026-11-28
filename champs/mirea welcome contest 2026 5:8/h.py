def colsum_sdvig(i,k):
    i-=1
    global m
    global strings
    global colomns
    global sum_colomns
    global sum_strings
    temp = strings[i]
   
    
    
    if k%len(temp) != 0:
        new_string = temp[k%len(temp):]+temp[:k%len(temp)]
        strings[i] = new_string
        for colomn in range(m):
            
           
            sum_colomns[colomn]+=new_string[colomn]-temp[colomn]
       
 
def rowsum_sdvig(i,k):
    i-=1
    global n
    global strings
    global colomns
    global sum_colomns
    global sum_strings
    temp = colomns[i]
    if k%len(temp) != 0:
        
        new_colomn = temp[k%len(temp):]+temp[:k%len(temp)]
        colomns[i] = new_colomn
        for string in range(n):
            
            
            sum_strings[string]+=new_colomn[string]-temp[string]
 
 
 
 
 
t = int(input())
for _ in range(t):
    n,m,model = map(str, input().split())
    
    n,m = int(n), int(m)
    if model == 'colsum':
        
        strings = [list(map(int, input().split())) for _ in range(n)]
        sum_colomns = [sum([string[i] for string in strings]) for i in range(m)]
        
        
        
    if model == 'rowsum':
        strings = [list(map(int, input().split())) for _ in range(n)]
        colomns = [[string[i] for string in strings] for i in range(m)]
        sum_strings = [sum(i) for i in strings]
    if model == 'colsum':
        q = int(input())
        for __ in range(q):
            
            
            d = list(map(str, input().split()))
            if len(d) == 3:
                colsum_sdvig(int(d[1]), int(d[2]))
            else:
                print(sum_colomns[int(d[1])-1])
    if model == 'rowsum':
        q = int(input())
        for __ in range(q):
            d = list(map(str, input().split()))
            if len(d) == 3:
                rowsum_sdvig(int(d[1]), int(d[2]))
            else:
                print(sum_strings[int(d[1])-1])
 