const1 = {0:'0', 1:'1', 2:'2', 3:'3', 4:'4', 5:'5', 6:'6', 7:'7', 8:'8', 9:'9', 10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
const2 = {'0':'0', '1':'1', '2':'2', '3':'3', '4':'4', '5':'5', '6':'6', '7':'7', '8':'8','9':'9','a':'10','b':'11','c':'12','d':'13', 'e':'14', 'f':'15'}


def pr_for_positive(number, bits):
    return format(number, f"0{bits}b")

def pr_for_negative(number, bits):
    magnitude = format(abs(number), f"0{bits - 1}b")
    direct_code = "1" + magnitude
    return direct_code

def inverse_for_negative(number, bits):
    binary = format(number, f"0{bits}b")
    inverse_code = "".join("1" if bit == "0" else "0" for bit in binary)
    return inverse_code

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

#1
print(pr_for_positive(13,8))
#2
print(pr_for_negative(-13,8))
#3
print(inverse_for_negative(-13,8))
#4
print(dop_for_negative(-13,8))
#7
#в результе сложения получается 0
print(int(addition(dop_for_negative(13,8), dop_for_negative(-13,8), 2)[0]))

#8 для разрядности 8бит диапазоны представления
#Прямой и обратный : от -127 до 127
#Дополнительный: от -128 до 127


