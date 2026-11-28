from math import log

print("1)")
data1 = 8192
def hartly(n):
    return log(n,2)
print(hartly(data1))
########################################################################################################################################################################
print("\n")
print("2)")
data2 = 'Data 2026'
def utf_8(string):
    encoded = string.encode("utf-8")
    return encoded
encoded = utf_8(data2)
binary = binary = [format(b, '08b') for b in encoded]
hexary = [hex(int(i,2))[2:] for i in binary]
bit_weight = 8*len(binary)
byte_wheight = len(binary)
print(binary)
print(hexary)
print(bit_weight, "bit, ", byte_wheight, "byte")
print(encoded.decode('utf-8') == data2)
########################################################################################################################################################################
print("\n")
print("3)")

def hamming(str1,str2):
    str1,str2 = str1[::-1], str2[::-1]
    temp = [i+1 for i in range(len(str1)) if str1[i]!=str2[i]]
    return len(temp), temp
data3 = ['11001011', '10011001', '11101110']
print('1-2)', *hamming(data3[0], data3[1]))
print('1-3)', *hamming(data3[0], data3[2]))
print('2-3)', *hamming(data3[1], data3[2]))
########################################################################################################################################################################
print("\n")
print("4)")
data4 = ('6754','2476')
const1 = {0:'0', 1:'1', 2:'2', 3:'3', 4:'4', 5:'5', 6:'6', 7:'7', 8:'8', 9:'9', 10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
const2 = {'0':'0', '1':'1', '2':'2', '3':'3', '4':'4', '5':'5', '6':'6', '7':'7', '8':'8','9':'9','a':'10','b':'11','c':'12','d':'13', 'e':'14', 'f':'15'}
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
    return [res[::-1], cnt]

temp = addition(data4[0], data4[1], 8)
print('Addition result:', temp[0])
print(f"переносов: {len(temp[1])}; в разрядах {','.join([str(i) for i in temp[1]])}")
flag1 = oct(int(data4[0], 8) + int(data4[1],8))[2:]
print(flag1 == temp[0])
def substraction(num1, num2, cc):
    flag = False
    cnt = 0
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
                    cnt+=1
                    break
                else:
                    num1[j]+=cc-1
                    j+=1
            res += const1[num1[i]+cc - num2[i]]
    if flag:
        res+='-'


    return res[::-1], cnt
print(f'Supstraction result: {substraction(data4[0], data4[1], 8)[0]} , заимствований {substraction(data4[0], data4[1], 8)[1]}')
flag2 = oct(int(data4[0], 8) - int(data4[1],8))[2:]
print(flag2 == substraction(data4[0], data4[1], 8)[0])
########################################################################################################################################################################
print("\n")
print("5)")
data5 =(1.1, 2.2, 3.3, 4.4)
print(f"{sum(data5):.50f}")
print(sum(data5) == 11)
print(f"{abs(sum(data5)) - 11:.50f}")

# False модет быть из-за неточности представления десятичных вещественных чисел в типе float, чем больше операций над ними, тем больше накапливается погрешность

