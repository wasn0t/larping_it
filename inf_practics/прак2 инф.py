{\rtf1\ansi\ansicpg1251\cocoartf2870
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import random\
from math import log,ceil\
\
def shennon(s):\
    return -sum([i*log(i,2) for i in s])\
    \
def hartly(n):\
    return log(n,2)\
\
string = 'abcbabddababcde'  # \uc0\u1101 \u1085 \u1090 \u1088 \u1086 \u1087 \u1080 \u1103  H = 3,666\
                            #5b 4a 3d  2c   1e\
                            #0  10 110 1110 1111 \uc0\u1087 \u1077 \u1088 \u1077 \u1084 \u1077 \u1085 \u1086 \u1077  \u1082 \u1086 \u1076 \u1080 \u1088 \u1086 \u1074 \u1072 \u1085 \u1080 \u1077 \
                            # 2,26 \uc0\u1073 \u1080 \u1090 /\u1089 \u1080 \u1084 \u1074 \u1086 \u1083 \
                            # \uc0\u1086 \u1073 \u1097 \u1080 \u1081  \u1086 \u1073 \u1098 \u1077 \u1084  34 \u1073 \u1080 \u1090 \u1072 \
def alfabet(string):\
    return sorted(set(string))\
\
def constant_code(string):\
    alf = alfabet(string)\
    N = len(alf)\
    lenbit = ceil(log(N,2))\
    res = \{\}\
    for i in range(N):\
        res[alf[i]] = '0'*(lenbit - len(str(bin(i)[2:]))) + str(bin(i)[2:])\
    return ["".join([res[i] for i in string]), res]\
\
fix_code = constant_code(string)[0] # 3\uc0\u1073 \u1080 \u1090 \u1072 /\u1089 \u1080 \u1084 \u1074 \u1086 \u1083 ; \u1086 \u1073 \u1097 \u1080 \u1081  \u1086 \u1073 \u1098 \u1077 \u1084  45 \u1073 \u1080 \u1090  \
fix_dict = constant_code(string)[1]\
\
def decode_const(string, code):\
    bitlen = 0\
    for _ in code:\
        bitlen = len(code[_])\
        break\
    decode_dict = \{\}\
    for i in code:\
        decode_dict[code[i]] = i\
    res = ''\
    for i in range(0, len(string), bitlen):\
        res += decode_dict[string[i:i+bitlen]]\
    return res\
\
decoded_fix_code = decode_const(fix_code, fix_dict)\
        \
print(string, fix_code, fix_dict, decoded_fix_code, sep = "\\n")\
\
def utf_8(string):\
    encoded = string.encode("utf-8")\
    binary = [format(b, '08b') for b in encoded]\
    return binary\
    \
print("".join(utf_8(string))) #15 \uc0\u1073 \u1072 \u1081 \u1090  = 120 \u1073 \u1080 \u1090 }