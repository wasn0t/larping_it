from itertools import product
from sympy import parse_expr, lambdify

def snf_to_func(expr_str):
    
    replacements = {
        '∧': '&',   
        '∨': '|',   
        '¬': '~'    
    }
    
    clean_str = expr_str
    for sym, op in replacements.items():
        clean_str = clean_str.replace(sym, op)
    expr = parse_expr(clean_str)
    var_list = sorted(list(expr.free_symbols), key=lambda s: s.name)
    
    base_func = lambdify(var_list, expr)
    vector_func = lambda vector: int(base_func(*vector))
    
    return vector_func




def table(func, num):
    temp = list(product('01', repeat = num))
    res = []
    for i in temp:
        string = tuple(int(j) for j in i)
        res.append(list(string) + [func(string)])
    return res

def f1(nabor):
    return nabor[0] and nabor[1]

def f2(nabor):
    return nabor[0] or nabor[1]

def f3(nabor):
    return nabor[0] or (nabor[1] and nabor[2])

def f4(nabor):
    return (nabor[0] and nabor[1]) or (nabor[0] and nabor[2])

def f5(n):
    return n[0] and (n[0] or n[1])
def f5_simpl(n):
    return n[0]

def f6(n):
    return (n[0] and n[1]) or (n[0] and n[1] and n[2])
def f6_simpl(n):
    return n[0] and n[1]
def f8(n):
    return (n[0] and n[1]) or (not(n[0]) and n[1])
def f8_simpl(n):
    return n[1]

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

print(f"1) {table(f1, 2)} \n СДНФ: {sdnf(f1,2)} \n СКНФ: {sknf(f1,2)}")
print(f"2) {table(f2, 2)} \n СКНФ: {sknf(f2,2)}")
print(f"3) {table(f3, 3)} \n СДНФ: {sdnf(f3,3)}")
print(f"4) {table(f4, 3)} \n СКНФ: {sknf(f4,3)}")
print(f"5) {is_equal_func(f5,f5_simpl,2)}")
print(f"6) {is_equal_func(f6,f6_simpl,3)}")
print(f"7) функции sdnf() и sknf()")
print(f"8) {sdnf(f8,3)}, {is_equal_func(f8,f8_simpl,3)}, {is_equal_func(snf_to_func(sdnf(f8)), f8, 3)} ")
print(f"9 последоватьльно: table() sdnf() sknf() snf_to_func() num_of_components() is_equal_func()")
