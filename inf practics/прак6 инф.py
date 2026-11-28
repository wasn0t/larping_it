import random
const1 = {0:'0', 1:'1', 2:'2', 3:'3', 4:'4', 5:'5', 6:'6', 7:'7', 8:'8', 9:'9', 10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
const2 = {'0':'0', '1':'1', '2':'2', '3':'3', '4':'4', '5':'5', '6':'6', '7':'7', '8':'8','9':'9','a':'10','b':'11','c':'12','d':'13', 'e':'14', 'f':'15'}

#1,2,3,4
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

temp = addition('132', '231', 4)
print(temp[0])
print(f"переносов: {len(temp[1])}; в разрядах {','.join([str(i) for i in temp[1]])}")

#5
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
                
#6
print(substraction('725', '346', 8))
temp = substraction('725', '346', 8)
print(addition('346', temp, 8)[0])

#7
n1 = random.randint(10**2,10**4)
n2 = random.randint(10**2,10**4)

print(addition(bin(n1)[2:], bin(n2)[2:], 2))
print(addition(oct(n1)[2:], oct(n2)[2:], 8))
print(addition(hex(n1)[2:], hex(n2)[2:], 16))

#8 структура не меняется в целом
#9 addition содержит счетчик. чем больше система счисления, тем меньше переносов(обычно), потому что число разрядов уменьшается
 