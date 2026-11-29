def long_comparsion(a,b):
    a,b = a.lstrip('0'), b.lstrip('0')
    if len(a) != len(b):
        if len(a) > len(b): return f"{a} > {b}"
        else: return f"{a} < {b}"
    else:
        try:
            i = 0
            while int(a[i]) == int(b[i]):
                i+=1 
            if int(a[i]) > int(b[i]): return f"{a} > {b}"
            else: return f"{a} < {b}"
        except:
            return f"{a} = {b}"

data1 = [("123", "45"), ("999", "999"), ("0012", "12"), ("1000", "999"), ("0", "0")]
print(f"1) {[long_comparsion(i[0], i[1]) for i in data1]}")


def long_substraction(a, b):
    a_clean = a.lstrip('0') or '0'
    b_clean = b.lstrip('0') or '0'
    sign = ""
    if len(a_clean) < len(b_clean) or (len(a_clean) == len(b_clean) and a_clean < b_clean):
        a_clean, b_clean = b_clean, a_clean
        sign = "-"
    if a_clean == b_clean:
        return "0"
    res = []
    borrow = 0
    for i in range(1, len(a_clean) + 1):
        digit_a = int(a_clean[-i])
        digit_b = int(b_clean[-i]) if i <= len(b_clean) else 0
        diff = digit_a - digit_b - borrow
        if diff < 0:
            diff += 10
            borrow = 1
        else:
            borrow = 0
        res.append(str(diff))
    ans = "".join(res[::-1]).lstrip('0') or "0"
    return sign + ans

data2 = [("123", "456"), ("1000", "1"), ("987654321", "123456789"), ("0", "0"), ("50", "50")]
print(f"2) {[long_substraction(i[0], i[1]) for i in data2]}")


def long_multiply_by_single(a, d):
    if d == 0 or a.lstrip('0') == '':
        return "0"
    a_clean = a.lstrip('0')
    res = []
    carry = 0
    for i in range(1, len(a_clean) + 1):
        prod = int(a_clean[-i]) * d + carry
        res.append(str(prod % 10))
        carry = prod // 10
    if carry > 0:
        res.append(str(carry))
    return "".join(res[::-1])

data3 = [("12345", 9), ("999", 9), ("100", 0), ("5", 1), ("0", 5)]
print(f"3) {[long_multiply_by_single(i[0], i[1]) for i in data3]}")


def long_addicion(a, b):
    res = []
    carry = 0
    i, j = len(a) - 1, len(b) - 1
    while i >= 0 or j >= 0 or carry:
        d_a = int(a[i]) if i >= 0 else 0
        d_b = int(b[j]) if j >= 0 else 0
        s = d_a + d_b + carry
        res.append(str(s % 10))
        carry = s // 10
        i -= 1
        j -= 1
    return "".join(res[::-1]).lstrip("0") or "0"

def long_multiply(a, b):
    a_clean = a.lstrip('0') or '0'
    b_clean = b.lstrip('0') or '0'
    if a_clean == '0' or b_clean == '0':
        return "0"
    results = []
    for i in range(1, len(b_clean) + 1):
        digit_b = int(b_clean[-i])
        if digit_b == 0:
            results.append("0" * i)
            continue
        res = []
        carry = 0
        for j in range(1, len(a_clean) + 1):
            digit_a = int(a_clean[-j])
            prod = digit_a * digit_b + carry
            res.append(str(prod % 10))
            carry = prod // 10
        if carry > 0:
            res.append(str(carry))
        current = "".join(res[::-1]) + "0" * (i - 1)
        results.append(current)
    total = "0"
    for r in results:
        total = long_addicion(total, r)
    return total

def factorial(n):
    if n == 0: return "1"
    res = "1"
    for i in range(1, n + 1):
        temp = "0"
        for _ in range(i):
            temp = long_multiply(temp, res)
        res = temp
    return res

data4 = [0, 5, 10, 20, 50]
print(f"4) {[factorial(i) for i in data4]}")

#5
def count_add_ops(a, b):
    ops = 0
    carry = 0
    i, j = len(a) - 1, len(b) - 1
    while i >= 0 or j >= 0 or carry:
        ops += 1
        d_a = int(a[i]) if i >= 0 else 0
        d_b = int(b[j]) if j >= 0 else 0
        carry = (d_a + d_b + carry) // 10
        i -= 1
        j -= 1
    return ops

def count_sub_ops(a, b):
    ops = 0
    borrow = 0
    i = len(a) - 1
    while i >= 0:
        ops += 1
        d_a = int(a[i])
        d_b = int(b[i]) if i < len(b) else 0
        if d_a - d_b - borrow < 0:
            borrow = 1
        else:
            borrow = 0
        i -= 1
    return ops

def gen_num(length):
    return "9" * length

data5 = [10, 50, 100, 500]
res5 = []
for l in data5:
    n1 = gen_num(l)
    n2 = gen_num(l)
    res5.append(f"L={l}: add={count_add_ops(n1, n2)}, sub={count_sub_ops(n1, n2)}")
print(f"5) {res5}")


def run_tests():
    tests = [("123", "456"), ("999", "1"), ("0", "0"), ("1000", "999"), ("456", "123")]
    passed = 0
    for a, b in tests:
        add_ok = long_addicion(a, b) == str(int(a) + int(b))
        sub_ok = long_substraction(a, b) == str(int(a) - int(b))
        if add_ok and sub_ok:
            passed += 1
    return f"Пройдено тестов: {passed}/{len(tests)}"

print(f"6) {run_tests()}")

data7 = [("123", "456"), ("999", "999"), ("100", "0"), ("12", "34")]
print(f"7) {[long_multiply(i[0], i[1]) for i in data7]}")

#8
def calculator(expr):
    parts = expr.split()
    if len(parts) != 3: return "Ошибка формата"
    a, op, b = parts
    if op == '+': return long_addicion(a, b)
    elif op == '-': return long_substraction(a, b)
    elif op == '*': return long_multiply(a, b)
    else: return "Неизвестная операция"

data8 = ["123456789123456789 + 987654321987654321", "1000 - 999", "123 * 456", "0 + 0"]
print(f"8) {[calculator(i) for i in data8]}")
        

