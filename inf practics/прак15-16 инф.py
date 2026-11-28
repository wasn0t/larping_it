def not_g(x): return 1 - x
def and_g(a, b): return a & b
def or_g(a, b): return a | b
def xor_g(a, b): return a ^ b
def nand_g(a, b): return 1 - (a & b)
def nor_g(a, b): return 1 - (a | b)

print("1)")
for x in [0,1]: print(f"NOT({x})={not_g(x)}")
for a in [0,1]:
    for b in [0,1]:
        print(f"AND({a},{b})={and_g(a,b)} OR({a},{b})={or_g(a,b)} XOR({a},{b})={xor_g(a,b)} NAND({a},{b})={nand_g(a,b)} NOR({a},{b})={nor_g(a,b)}")

print("2)")
print("NOT:")
print("x|y")
for x in [0,1]: print(f"{x}|{not_g(x)}")
for name, fn in [("AND",and_g),("OR",or_g),("XOR",xor_g),("NAND",nand_g),("NOR",nor_g)]:
    print(f"\n{name}:")
    print("x1|x2|y")
    for a in [0,1]:
        for b in [0,1]:
            print(f"{a}|{b}|{fn(a,b)}")

print("3)")
print("x1|x2|XOR|mod2")
for a in [0,1]:
    for b in [0,1]:
        print(f"{a}|{b}|{xor_g(a,b)}|{(a+b)%2}")

print("4)")
def half_adder(x, y):
    return x ^ y, x & y
print("x|y|S|C")
for x in [0,1]:
    for y in [0,1]:
        s, c = half_adder(x, y)
        print(f"{x}|{y}|{s}|{c}")
s, c = half_adder(1, 1)
print(f"x=1,y=1 => S={s}, C={c}")

print("5)")
def full_adder(x, y, cin):
    s = x ^ y ^ cin
    cout = (x & y) | (cin & (x ^ y))
    return s, cout
print("x|y|cin|S|C")
for x in [0,1]:
    for y in [0,1]:
        for cin in [0,1]:
            s, c = full_adder(x, y, cin)
            print(f"{x}|{y}|{cin}|{s}|{c}")
s, c = full_adder(1, 0, 1)
print(f"x=1,y=0,cin=1 => S={s}, C={c}")

print("6)")

print("x|y|cin|S|C")
for x in [0,1]:
    for y in [0,1]:
        for cin in [0,1]:
            s, c = full_adder(x, y, cin)
            print(f"{x}|{y}|{cin}|{s}|{c}")

print("7)")
def half_adder_7(x, y):
    s = xor_g(x, y)
    c = and_g(x, y)
    return s, c

def full_adder_7(x, y, cin):
    s1, c1 = half_adder_7(x, y)
    s, c2 = half_adder_7(s1, cin)
    c = or_g(c1, c2)
    return s, c

print("Полусумматор:")
print("x|y|S|C")
for x in [0,1]:
    for y in [0,1]:
        s, c = half_adder_7(x, y)
        print(f"{x}|{y}|{s}|{c}")

print("Полный сумматор:")
print("x|y|cin|S|Cout")
for x in [0,1]:
    for y in [0,1]:
        for cin in [0,1]:
            s, cout = full_adder_7(x, y, cin)
            print(f"{x}|{y}|{cin}|{s}|{cout}")

print("8)")

print(f"NOT через NAND:{nand_g(0,0)},{nand_g(1,1)}")
print(f"AND через NAND:{not_g(nand_g(0,0))},{not_g(nand_g(0,1))},{not_g(nand_g(1,0))},{not_g(nand_g(1,1))}")
print(f"OR через NAND:{nand_g(not_g(0),not_g(0))},{nand_g(not_g(0),not_g(1))},{nand_g(not_g(1),not_g(0))},{nand_g(not_g(1),not_g(1))}")

print(f"NOT через NOR:{nor_g(0,0)},{nor_g(1,1)}")
print(f"OR через NOR:{not_g(nor_g(0,0))},{not_g(nor_g(0,1))},{not_g(nor_g(1,0))},{not_g(nor_g(1,1))}")
print(f"AND через NOR:{nor_g(not_g(0),not_g(0))},{nor_g(not_g(0),not_g(1))},{nor_g(not_g(1),not_g(0))},{nor_g(not_g(1),not_g(1))}")

print("9)")
def ripple_carry_adder(a, b):
    n = max(len(a), len(b))
    a = a.zfill(n)[::-1]
    b = b.zfill(n)[::-1]
    result = []
    carry = 0
    carries = []
    for i in range(n):
        x, y = int(a[i]), int(b[i])
        s, c = full_adder(x, y, carry)
        result.append(s)
        carries.append(carry)
        carry = c
    result.append(carry)
    result_str = ''.join(map(str, reversed(result)))
    carry_str = ''.join(map(str, reversed(carries)))
    
    sign_of = 0
    if len(a) == len(b) and a[-1] == b[-1] and result[-1] != int(a[-1]):
        sign_of = 1
    return result_str, carry, carry_str, sign_of

a = "1011"
b = "0111"
res, cout, carries, so = ripple_carry_adder(a, b)
print(f"{a} + {b} = {res} (cout={cout}, carries={carries}, sign_of={so})")
print(f"Проверка Python: {int(a,2)} + {int(b,2)} = {int(a,2)+int(b,2)} = {bin(int(a,2)+int(b,2))}")

a2 = "1101"
b2 = "1010"
res2, cout2, carries2, so2 = ripple_carry_adder(a2, b2)
print(f"{a2} + {b2} = {res2} (cout={cout2}, carries={carries2}, sign_of={so2})")
print(f"Python: {int(a2,2)} + {int(b2,2)} = {int(a2,2)+int(b2,2)} = {bin(int(a2,2)+int(b2,2))}")

print("10)")
import random
M = 1000
n = 8
matches = 0
mismatches = 0
diff = []

for _ in range(M):
    x = random.randint(0, (1 << n) - 1)
    y = random.randint(0, (1 << n) - 1)
    a_bin = format(x, f'0{n}b')
    b_bin = format(y, f'0{n}b')
    res, cout, carries, so = ripple_carry_adder(a_bin, b_bin)
    expected = format(x + y, f'0{n+1}b')
    if res == expected:
        matches += 1
    else:
        mismatches += 1
        if len(diff) < 5:
            diff.append((a_bin, b_bin, res, expected))

print(f"тестов: {M}")
print(f"совпадений: {matches}")
print(f"расхождений: {mismatches}")
print(f"% совпадений: {matches/M:.4f}")
print(f"% расхождений: {mismatches/M:.4f}")
if diff:
    print("расхождения")
    for ex in diff:
        print(f"  {ex[0]} + {ex[1]} = {ex[2]} (эталон: {ex[3]})")
else:
    print("расхождений нет")