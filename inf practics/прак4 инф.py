{\rtf1\ansi\ansicpg1251\cocoartf2870
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww27620\viewh13620\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import random\
from itertools import product\
from math import log, ceil\
def toDec(num, cc):\
    try: \
        return int(str(num), cc)\
    except: \
        return f"\uc0\u1053 \u1077 \u1076 \u1086 \u1087 \u1091 \u1089 \u1090 \u1080 \u1084 \u1072 \u1103  \u1094 \u1080 \u1092 \u1088 \u1072  \u1076 \u1083 \u1103  \{cc\}-\u1088 \u1080 \u1095 \u1085 \u1086 \u1081  \u1089 \u1080 \u1089 \u1090 \u1077 \u1084 \u1099  \u1089 \u1095 \u1080 \u1089 \u1083 \u1077 \u1085 \u1080 \u1103 "\
print(toDec(123445, 8))\
\
\
\
def toAnotherFromDec1(num, cc):\
    if cc > 36:\
        return "\uc0\u1052 \u1072 \u1082 \u1089 \u1080 \u1084 \u1072 \u1083 \u1100 \u1085 \u1072 \u1103  \u1089 \u1080 \u1089 \u1090 \u1077 \u1084 \u1072  \u1089 \u1095 \u1080 \u1089 \u1083 \u1077 \u1085 \u1080 \u1103  - 36-\u1088 \u1080 \u1095 \u1085 \u1072 \u1103 "\
    const = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"\
    res = ''\
    while num!=0:\
        res += const[num%cc]\
        \
        num //= cc\
    if res != "":\
        return res[::-1]\
    else:\
        return "0"\
\
def toAnotherFromDec2(num, cc):\
    if cc > 36:\
        return "\uc0\u1052 \u1072 \u1082 \u1089 \u1080 \u1084 \u1072 \u1083 \u1100 \u1085 \u1072 \u1103  \u1089 \u1080 \u1089 \u1090 \u1077 \u1084 \u1072  \u1089 \u1095 \u1080 \u1089 \u1083 \u1077 \u1085 \u1080 \u1103  - 36-\u1088 \u1080 \u1095 \u1085 \u1072 \u1103 "\
    const = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"\
    temp = ceil(log(num+1,cc)) - 1\
    res = ""\
    while temp != -1:\
        if cc**temp <= num:\
            res += const[(num//cc**temp)]\
            num -= (num//cc**temp)*cc**temp\
        else:\
            res += "0"\
        temp-=1\
    return res\
\
print(toAnotherFromDec1(64, 3))\
\
print(toAnotherFromDec2(64, 3))\
        \
    }