from itertools import product

def table(func, num):
    temp = list(product('01', repeat = num))
    res = []
    for i in temp:
        string = tuple(int(j) for j in i)
        res.append(list(string) + [func(string)])
    return res

def f1(nabor):
    return not(nabor[0]) or nabor[1]

def f2(nabor):
    return nabor[0] and not(nabor[1])

def f3(nabor):
    return nabor[0] or (nabor[1] and nabor[2])

const = ('x','y','z')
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

def is_equal_func(func1, func2, num):
    return table(func1, num) == table(func2, num)

def num_of_components(snf):
    return snf.count('(')

print(f"1) {sdnf(f1, 2)}")
print(f"2) {sknf(f2, 2)}")
print(f"3) СДНФ: {sdnf(f3, 3)}\n   СКНФ: {sknf(f3,3)}")
print("4) функция sdnf")
print("5) функция sknf")
print("6) функция is_equal_func")
print("7,8) функция num_of_components (считает количесво элементарных компонентов)")
print("9,10) функции sdnf, sknd, is_equal_func, num_of_components")
