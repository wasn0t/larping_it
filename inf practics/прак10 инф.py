import math
import random

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def simplify(n, d):
    g = gcd(abs(n), abs(d))
    return n // g, d // g

def eval_frac_expr(expr, vals):
    expr = expr.strip()
    if expr in vals:
        return vals[expr]
    if expr.startswith("(") and expr.endswith(")"):
        expr = expr[1:-1]
    
    depth = 0
    split_idx = -1
    main_op = ""
    for i in range(len(expr)-1, -1, -1):
        if expr[i] == ")":
            depth += 1
        elif expr[i] == "(":
            depth -= 1
        elif depth == 0 and expr[i] in ["+", "-", "*", "/"]:
            split_idx = i
            main_op = expr[i]
            break
    
    if split_idx != -1:
        left_expr = expr[:split_idx].strip()
        right_expr = expr[split_idx+1:].strip()
        n1, d1 = eval_frac_expr(left_expr, vals)
        n2, d2 = eval_frac_expr(right_expr, vals)
        
        if main_op == "+":
            return simplify(n1 * d2 + n2 * d1, d1 * d2)
        elif main_op == "-":
            return simplify(n1 * d2 - n2 * d1, d1 * d2)
        elif main_op == "*":
            return simplify(n1 * n2, d1 * d2)
        elif main_op == "/":
            return simplify(n1 * d2, d1 * zn2)
    return vals[expr]

def gen_groupings(vars, ops):
    if len(vars) == 1:
        return [vars[0]]
    res = []
    for i in range(1, len(vars)):
        lefts = gen_groupings(vars[:i], ops[:i-1])
        rights = gen_groupings(vars[i:], ops[i:])
        for l in lefts:
            for r in rights:
                res.append("(" + l + " " + ops[i-1] + " " + r + ")")
    return res

vars = ['a', 'b', 'c', 'd']
ops = ['+', '*', '-', '/']
groupings = gen_groupings(vars, ops)

vals_float = {'a': 0.1, 'b': 0.2, 'c': 10000.0, 'd': 0.0001}
vals_frac = {'a': (1, 10), 'b': (1, 5), 'c': (10000, 1), 'd': (1, 10000)}

min_err = float('inf')
max_err = -1.0
min_g = ""
max_g = ""

print("9)")
for i in range(len(groupings)):
    expr = groupings[i]
    val = eval(expr, {}, vals_float)
    exact_n, exact_d = eval_frac_expr(expr, vals_frac)
    exact = exact_n / exact_d
    abs_err = abs(val - exact)
    rel_err = abs_err / abs(exact) if exact != 0 else 0.0
    
    if abs_err < min_err:
        min_err = abs_err
        min_g = expr
    if abs_err > max_err:
        max_err = abs_err
        max_g = expr
        
    print("выражение:", expr)
    print("результат:", val)
    print("абс погрешность:", abs_err)
    print("отн погрешность:", rel_err)
    print("\n")

print("минимальная погрешность у:", min_g)
print("максимальная погрешность у:", max_g)
print("структура выражения и порядок операций существенно влияют на точность из-за накопления ошибок округления")

print("10)")
y = 0.1
scales = [10**i for i in range(1, 18)]
print("масштаб", "результат", "абс погрешность", sep="\t")

degradation_start = -1
for x in scales:
    res = (x + y) - x
    abs_err = abs(res - y)
    print(x, res, abs_err, sep="\t")
    if abs_err > 1e-5 and degradation_start == -1:
        degradation_start = x

print("момент деградации точности:", degradation_start)
print("при увеличении масштаба входных данных происходит потеря значащих разрядов мантиссы, что приводит к деградации точности вычислений")