{\rtf1\ansi\ansicpg1251\cocoartf2870
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww27620\viewh13620\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import random\
from itertools import product\
message = "101011"\
ones = message.count("1")\
p = ones % 2\
codeword = message + str(p)\
\
received = list(codeword)\
received[2] = "0" if received[2] == "1" else "1"   # \uc0\u1084 \u1086 \u1076 \u1077 \u1083 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1080 \u1077  \u1086 \u1076 \u1080 \u1085 \u1086 \u1095 \u1085 \u1086 \u1081  \u1086 \u1096 \u1080 \u1073 \u1082 \u1080 \
received = "".join(received)\
\
check = received.count("1") % 2\
\
print("\uc0\u1057 \u1086 \u1086 \u1073 \u1097 \u1077 \u1085 \u1080 \u1077 :", message)\
print("\uc0\u1050 \u1086 \u1076 \u1086 \u1074 \u1086 \u1077  \u1089 \u1083 \u1086 \u1074 \u1086 :", codeword)\
\
\
print("\\n")\
\
a = "1010110"\
b = "1000011"\
\
d = sum(x != y for x, y in zip(a, b))\
\
print("\uc0\u1057 \u1083 \u1086 \u1074 \u1086  1:", a)\
print("\uc0\u1057 \u1083 \u1086 \u1074 \u1086  2:", b)\
print("\uc0\u1056 \u1072 \u1089 \u1089 \u1090 \u1086 \u1103 \u1085 \u1080 \u1077  \u1061 \u1101 \u1084 \u1084 \u1080 \u1085 \u1075 \u1072 :", d)\
\
print("\\n")\
\
\
message = "1010"\
encoded = ''.join("111" if b == "1" else "000" for b in message)\
\
# \uc0\u1086 \u1096 \u1080 \u1073 \u1082 \u1072  \u1074  \u1087 \u1077 \u1088 \u1074 \u1086 \u1081  \u1090 \u1088 \u1086 \u1081 \u1082 \u1077 : \u1084 \u1077 \u1085 \u1103 \u1077 \u1084  \u1074 \u1090 \u1086 \u1088 \u1086 \u1081  \u1073 \u1080 \u1090 \
broken = list(encoded)\
broken[1] = "0" if broken[1] == "1" else "1"\
broken = "".join(broken)\
\
def majority(triple: str) -> str:\
    return "1" if triple.count("1") >= 2 else "0"\
\
decoded = ''.join(majority(broken[i:i+3]) for i in range(0, len(broken), 3))\
\
print("\uc0\u1048 \u1089 \u1093 \u1086 \u1076 \u1085 \u1086 \u1077  \u1089 \u1086 \u1086 \u1073 \u1097 \u1077 \u1085 \u1080 \u1077 :", message)\
print("\uc0\u1058 \u1088 \u1086 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1085 \u1099 \u1081  \u1082 \u1086 \u1076 :", encoded)\
print("\uc0\u1055 \u1088 \u1080 \u1085 \u1103 \u1090 \u1086  \u1089  \u1086 \u1096 \u1080 \u1073 \u1082 \u1086 \u1081 :", broken)\
print("\uc0\u1044 \u1077 \u1082 \u1086 \u1076 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1086 :", decoded)\
\
\
\
print("\\n")\
\
\
def hamming74_encode(data_bits: str) -> str:\
    d1, d2, d3, d4 = (int(x) for x in data_bits)\
    p1 = d1 ^ d2 ^ d4\
    p2 = d1 ^ d3 ^ d4\
    p4 = d2 ^ d3 ^ d4\
    code = [p1, p2, d1, p4, d2, d3, d4]\
    return ''.join(str(x) for x in code)\
\
def hamming74_syndrome(code_bits: str) -> int:\
    b = [int(x) for x in code_bits]\
    s1 = b[0] ^ b[2] ^ b[4] ^ b[6]\
    s2 = b[1] ^ b[2] ^ b[5] ^ b[6]\
    s4 = b[3] ^ b[4] ^ b[5] ^ b[6]\
    return s1 * 1 + s2 * 2 + s4 * 4\
\
def hamming74_correct(code_bits: str) -> str:\
    b = [int(x) for x in code_bits]\
    pos = hamming74_syndrome(code_bits)\
    if pos != 0:\
        b[pos - 1] ^= 1\
    return ''.join(str(x) for x in b)\
\
data = "1011"\
code = hamming74_encode(data)\
\
broken = list(code)\
broken[4] = "0" if broken[4] == "1" else "1"   # \uc0\u1086 \u1096 \u1080 \u1073 \u1082 \u1072  \u1074  \u1087 \u1086 \u1079 \u1080 \u1094 \u1080 \u1080  5\
broken = ''.join(broken)\
\
syn = hamming74_syndrome(broken)\
fixed = hamming74_correct(broken)\
\
print("\uc0\u1044 \u1072 \u1085 \u1085 \u1099 \u1077 :", data)\
print("\uc0\u1050 \u1086 \u1076  \u1061 \u1101 \u1084 \u1084 \u1080 \u1085 \u1075 \u1072 :", code)\
print("\uc0\u1055 \u1088 \u1080 \u1085 \u1103 \u1090 \u1086  \u1089  \u1086 \u1096 \u1080 \u1073 \u1082 \u1086 \u1081 :", broken)\
print("\uc0\u1057 \u1080 \u1085 \u1076 \u1088 \u1086 \u1084 :", syn)\
print("\uc0\u1048 \u1089 \u1087 \u1088 \u1072 \u1074 \u1083 \u1077 \u1085 \u1086 :", fixed)\
\
\
\
def random_4bit_word():\
    data = ["".join(i) for i in (product("01", repeat = 4))]\
    return data[random.randint(0, len(data)-1)]\
print("\\n"*4)   \
temp = random_4bit_word()\
\
print(f"\uc0\u1080 \u1089 \u1093 \u1086 \u1076 \u1085 \u1086 \u1077  \u1082 \u1086 \u1076 \u1086 \u1074 \u1086 \u1077  \{temp\}")\
\
res1 = [int(i) for i in temp+str(temp.count("1")%2)]\
res2 = [int(i) for i in ''.join("111" if b == "1" else "000" for b in temp)]\
res3 = [int(i) for i in hamming74_encode(temp)]\
print("".join(list(map(str ,res1))), "\uc0\u1073 \u1080 \u1090  \u1095 \u1077 \u1090 \u1085 \u1086 \u1089 \u1090 \u1080 ")\
print("".join(list(map(str ,res2))), "\uc0\u1090 \u1088 \u1086 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1080 \u1077 ")\
print("".join(list(map(str ,res3))), "\uc0\u1093 \u1077 \u1084 \u1084 \u1080 \u1085 \u1075 ")\
broke = random.randint(0,3)\
broke_tr = random.randint(0,11)\
broke_he = \{0:2, 1:4, 2:5, 3:6\}[broke]\
\
res1[broke] = abs(res1[broke] - 1)\
res2[broke_tr] = abs(res2[broke_tr] - 1)\
res3[broke_he] = abs(res3[broke_he] - 1)\
\
res1 = "".join([str(i) for i in res1])\
res2 = "".join([str(i) for i in res2])\
res3 = "".join([str(i) for i in res3])\
print(res1, "\uc0\u1089 \u1083 \u1086 \u1084 \u1072 \u1085 \u1099 \u1081  \u1073 \u1080 \u1090  \u1095 \u1077 \u1090 \u1085 \u1086 \u1089 \u1090 \u1080 ")\
print(res2, "\uc0\u1089 \u1083 \u1086 \u1084 \u1072 \u1085 \u1086 \u1077  \u1090 \u1088 \u1086 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1080 \u1077 ")\
print(res3, "\uc0\u1089 \u1083 \u1086 \u1084 \u1072 \u1085 \u1099 \u1081  \u1093 \u1101 \u1084 \u1084 \u1080 \u1085 \u1075 ")\
\
if res1.count("1") % 2 == 1:\
    print("\uc0\u1086 \u1096 \u1080 \u1073 \u1082 \u1072  in res1 \u1086 \u1073 \u1085 \u1072 \u1088 \u1091 \u1078 \u1077 \u1085 \u1072 ")\
\
decoded_res2 = ''.join(majority(res2[i:i+3]) for i in range(0, len(res2), 3))\
\
print("\uc0\u1086 \u1096 \u1080 \u1073 \u1082 \u1072  in res2 \u1074 \u1099 \u1103 \u1074 \u1083 \u1077 \u1085 \u1072  \u1080  \u1080 \u1089 \u1087 \u1088 \u1072 \u1074 \u1083 \u1077 \u1085 \u1072 ", decoded_res2)\
\
\
print(f"\uc0\u1086 \u1096 \u1080 \u1073 \u1082 \u1072  in res3 \u1074 \u1099 \u1103 \u1074 \u1083 \u1077 \u1085 \u1072  \u1074  \u1087 \u1086 \u1079 \u1080 \u1094 \u1080 \u1080  \{hamming74_syndrome(res3)\} \u1080  \u1080 \u1089 \u1087 \u1088 \u1072 \u1074 \u1083 \u1077 \u1085 \u1072 , \{hamming74_correct(res3)\}") \
\
\
\
    }