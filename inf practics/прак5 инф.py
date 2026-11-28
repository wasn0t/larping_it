import random
const1 = {0:'0', 1:'1', 2:'2', 3:'3', 4:'4', 5:'5', 6:'6', 7:'7', 8:'8', 9:'9', 10:'A', 11:'B', 12:'C', 13:'D', 14:'E', 15:'F'}
const2 = {'0':'0', '1':'1', '2':'2', '3':'3', '4':'4', '5':'5', '6':'6', '7':'7', '8':'8','9':'9','a':'10','b':'11','c':'12','d':'13', 'e':'14', 'f':'15'}
#1
def bin_to_oct(n): 
    n = n.lstrip('0')
    print(n)
    n = ('0'*((3-len(n)%3)%3) + n)[::-1]
    print(n)
    res = ''
    for _ in range(0, len(n), 3):
        res += str(sum([int(n[_+i])*2**i for i in range(3)]))
    return res[::-1]

print(bin_to_oct('10101010'))
print(oct(int('10101010',2))[2:])
#2
def bin_to_hex(n):
    n = n.lstrip('0')
    n = ('0'*((4-len(n)%4)%4) + n)[::-1]
    res = ''
    for _ in range(0, len(n)-1, 4):
        res += const1[(sum([int(n[_+i])*2**i for i in range(4)]))]
    return res[::-1]

print(bin_to_hex('10101010'))
print(hex(int('10101010',2))[2:].upper())
#3
def oct_to_bin(n):
    n = n.lstrip('0')
    res = ''
    for digit in n:
        res += '0'*((3-len(bin(int(digit))[2:])%3)%3) + bin(int(digit))[2:]
    return res

print(oct_to_bin('252').lstrip('0'))
print(bin(int('252',8))[2:])
#4
def hex_to_bin(n):
    n = n.lstrip('0')
    res = ''
    n = n.lower()
    for digit in n:
        res += '0'*((4-len(bin(int(const2[digit]))[2:])%4)%4) + bin(int(const2[digit]))[2:]
    return res

print(hex_to_bin('AA').lstrip('0'))
print(bin(int('AA',16))[2:])

#5
def oct_to_hex(n):
    return bin_to_hex(oct_to_bin(n))

def hex_to_oct(n):
    return bin_to_oct(hex_to_bin(n))

#6
print(oct_to_hex('252'))
print(hex_to_oct('aa'))

#7 так как использован l.strip('0'), ведущие нули никак не влияют на ответ
#8 преимущество заключается в том, что не требует перевода в промежуточную систему счисления (10-ую)

#9
data_bin = [bin(random.randint(10**1,10**4))[2:] for _ in range(10)]
data_oct = [bin_to_oct(n) for n in data_bin]
data_hex = [bin_to_hex(n) for n in data_bin]
print('переводы из 2-ой в 8-ую и 16-ую системы счисления:')
for i in range(10):
    print(data_bin[i], data_oct[i], data_hex[i])

#10) сохраняются все математические свойства, однако ведущие нули пропадают насовсем, что является проблемой,
#если, например, числло было строго 15-битным, и восстановить их мы можем, только если знаем исходную длину
#также теряется возможность явно понять вес Хэмминга и соответствие конкретной битовой маске
#однозначность перехода очевидна(не включая ведущие нули), но восстановление исходных групп бит возможно только в триады/тетрады