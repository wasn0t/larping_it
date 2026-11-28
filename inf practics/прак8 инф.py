import math
const1 = {0:'0', 1:'1', 2:'2', 3:'3', 4:'4', 5:'5', 6:'6', 7:'7', 8:'8', 9:'9', 10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
const2 = {'0':'0', '1':'1', '2':'2', '3':'3', '4':'4', '5':'5', '6':'6', '7':'7', '8':'8','9':'9','a':'10','b':'11','c':'12','d':'13', 'e':'14', 'f':'15'}


def dop_for_negative(number, bits):
    twos_complement = format((1 << bits) + number, f"0{bits}b")
    return twos_complement

def addition(num1, num2, cc):
    cnt = []
    num1,num2 = num1.lstrip('0'), num2.lstrip('0')
    if len(num1) < len(num2):
        num1 = '0'*(len(num2)-len(num1))+num1
    else:
        num2 = '0'*(len(num1)-len(num2))+num2
    num1, num2 = num1[::-1], num2[::-1]
    flag = 0
    res = ''
    for i in range(len(num1)):
        temp = int(const2[num1[i]]) + int(const2[num2[i]]) + flag
        if temp > cc-1:
            cnt.append(i+1)
            flag = temp//cc
            temp = temp%cc
        else:
            flag = 0
        res+=const1[temp]
    if flag!=0:
        res += const1[flag]
    return [res[:8][::-1], cnt]

def substraction(num1, num2, cc):
    flag = False
    if int(num1,cc)<int(num2,cc):
        num1, num2 = num2, num1
        flag = True
    num1,num2 = num1.lstrip('0'), num2.lstrip('0')     
    num2 = '0'*(len(num1)-len(num2))+num2
    num1, num2 = num1[::-1], num2[::-1]

    num1, num2 = [int(const2[i]) for i in num1], [int(const2[i]) for i in num2]
    res = ''
    for i in range(len(num1)):
        if num1[i] >= num2[i]:
            res += const1[num1[i]- num2[i]]
        else:
            j = i+1
            while True:
                if num1[j] != 0:
                    num1[j]-=1
                    break
                else:
                    num1[j]+=cc-1
                    j+=1
            res += const1[num1[i]+cc - num2[i]]
    if flag:
        res+='-'


    return res[::-1]

def dop_to_int(num, bits):
    value = int(num, 2)
    mask = (1 << bits) - 1
    value &= mask
    sign_bit = 1 << (bits - 1)
    if value & sign_bit:
        return value - (1 << bits)
    return value



#1 13 + 14 = 27
print(dop_to_int(addition(dop_for_negative(13,8), dop_for_negative(14,8),2)[0],8))

#2 14 - 13 = 1
print(dop_to_int(addition(dop_for_negative(14,8), dop_for_negative(-13,8),2)[0],8))
#3 реализовано через проверку выхода из диапазона значений
def ifOverFlowByAddition(num1,num2,bits):
    if num1+num2 > 2**(bits-1) - 1 or num1+num2 < -2**(bits-1): return True
    else: return False

#4 диапазон при разрядности равной n : [-2**(n-1);2**(n-1)-1]
#чем больше разрядность, тем больше диапазон

#5,6
def normFloat(num):
    mantissa, exponent = math.frexp(num)

    return [mantissa, exponent]


print(normFloat(12.75))

#7 выдает false
def proverka(n):
    x = 1/n
    temp = sum([x for _ in range(n)])
    return temp

print(proverka(10) == 1)

x = 0.1
y = sum([0.1 for _ in range(10)])
#8
print(y == 1.0) #true



print(proverka(10) == 1) #true
print(proverka(20) == 1) #true
print(proverka(32) == 1) #true
print(0.1+0.2==0.3) #false (есть ошибки)
