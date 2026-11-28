t = int(input())
 
def f(x_t,y_t,x_q,y_q):
    r_y = abs(y_t-y_q)
    r_x = abs(x_t-x_q)
    return max(r_x, r_y)
 
for _ in range(t):
    p,s = map(int, input().split())
    x_t = list(map(int, input().split()))
    y_t = list(map(int, input().split()))
    x_q = list(map(int, input().split()))
    y_q = list(map(int, input().split()))
 
    for point in range(p):
        res = 9*10**9
        for square in range(s):
            res = min(res, f(x_t[point], y_t[point], x_q[square], y_q[square]))
        print(res, end = ' ')
    print("")