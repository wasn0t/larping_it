import math

def fix16(x):
    scaled = round(x * 256)
    if scaled > 2**15-1: 
        scaled = 2**15-1
    if scaled < -2**15: 
        scaled = -2**15
    return scaled / 256

def float16(x):
    if x == 0: 
        return 0.0
    sign = -1 if x < 0 else 1
    x_abs = abs(x)
    m, e = math.frexp(x_abs)
    scaled = round(m * 1024) / 1024
    return sign * scaled * (2**e)

print("9)")
numbers = [0.1, 0.2, 0.3, 1.5, 3.625, 10.1, 100.7, 0.001]


fixed_sum = 0
float_sum = 0

for x in numbers:
    fx = fix16(x)
    flx = float16(x)
    err_f = abs(x - fx)
    err_fl = abs(x - flx)
    fixed_sum += err_f
    float_sum += err_fl
    print(f"{x}\t{fx}\t{err_f:.6f}\t{flx}\t{err_fl:.6f}")

print(f"суммарная ошибка fix: {fixed_sum:.6f}")
print(f"суммарная ошибка float: {float_sum:.6f}")

if fixed_sum < float_sum:
    print("с фиксированной точкой точнее")
else:
    print("плавающей точкой точнее")

print("\n10)")
val_fixed = 0
val_float = 0.0
step = 0.1
n = 10

print(f"сложение {step} {n} раз")
for _ in range(n):
    valuefixed = fix16(val_fixed + step)
    valuefloat += step

print(f"fix: {valuefixed}, ошибка: {abs(valuefixed - 1.0):.6f}")
print(f"float: {valuefloat}, ошибка: {abs(valuefloat - 1.0):.6f}")

val_fixed2 = 0
val_float2 = 0.0
step2 = 0.001
n2 = 1000


for _ in range(n2):
    valuefixed2 = fix16(valuefixed2 + step2)
    valuefloat2 += step2

print(f"fix: {valuefixed2}, ошибка: {abs(valuefixed2 - 1.0):.6f}")
print(f"float: {valuefloat2}, ошибка: {abs(valuefloat2 - 1.0):.6f}")