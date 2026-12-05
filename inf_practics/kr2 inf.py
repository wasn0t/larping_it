#1
def F1(a,b): return a or (a and (not(b)))
def F1_new(a,b): return a
# a b F F_new
# 0 0 0 0
# 0 1 0 0
# 1 0 1 1
# 1 1 1 1
flag = True
for a in range(2):
    for b in range(2):
        if F(a,b) != F_new(a,b): flag = False
if flag: print('Эквивалентны на всех наборах')


def table(func, num):
    temp = list(product('01', repeat = num))
    res = []
    for i in temp:
        string = tuple(int(j) for j in i)
        res.append(list(string) + [func(string)])
    return res

def sdnf(func, num):
    mx = table(func, num)
    res = ""
    for string in mx:
        if string[-1] == 1:
            res += '('
            for n in range(len(string)-1):
                res += str(const[n]) if string[n] == 1 else "¬"+str(const[n])
                res += ' ∧ '
        if string[-1] == 1:
            res = res[:-3]
            res += ')'
            res += ' ∨ '
    res = res[:-3]
    return res

def sknf(func, num):
    mx = table(func, num)
    res = ""
    for string in mx:
        if string[-1] == 0:
            res += '('
            for n in range(len(string)-1):
                res += str(const[n]) if string[n] == 0 else "¬"+str(const[n])
                res += ' ∨ '
        if string[-1] == 0:
            res = res[:-3]
            res += ')'
            res += ' ∧ '
    res = res[:-3]
    return res
#2
def F2(nabor): return (nabor[0] or nabor[1]) and (not(nabor[2]))
print(*table(F2))
