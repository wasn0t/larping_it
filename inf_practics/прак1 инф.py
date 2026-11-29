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
def chastota(lenn):\
    return [random.randint(1,lenn) for _ in range(lenn)]\
    \
def chastota_v_veroyatnost(l):\
    return [i/sum(l) for i in l]\
\
def nabor(lenn):\
    l = 0\
    r = 1/(lenn-1)\
    s = [random.uniform(l,r) for _ in range(lenn-1)]\
    s.append(1-sum(s))\
    return s\
\
print("1)", hartly(64))\
print("2)", ceil(hartly(10)))\
print("3)",shennon([0.4,0.3,0.2,0.1]))\
print("4)",hartly(5), shennon([0.2,0.2,0.2,0.2,0.2]))\
print("5)",shennon([0.6,0.3,0.1]))\
print("6)", shennon(nabor(8)))\
\
a1 = [0.2,0.2,0.2,0.2,0.2]\
a2 = [0.4,0.3,0.2,0.05,0.05]\
a3 = [0.6,0.2,0.05,0.05,0.1]\
\
print("7)", shennon(a1),shennon(a2),shennon(a3))\
print("8)", hartly(len(a1)), shennon(a1), "\\n", hartly(len(a3)), shennon(a1))\
print("9)")\
\
for _ in range(5):\
    temp = nabor(4)\
    print(temp,shennon(temp))\
    \
print("10)")\
\
temp = chastota(random.randint(3,7))\
print(temp)\
print(chastota_v_veroyatnost(temp))\
print(sum(chastota_v_veroyatnost(temp)))\
print(shennon(chastota_v_veroyatnost(temp)))}