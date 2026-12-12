# Set of functions working on random lists (sums, max, averages, merging lists)

from random import randrange
l=[]
m=[]
n=[]

def zad1(l):
    l = [randrange(1, 21) for i in range(10)]
    print(l)
    s=0
    for i in l:
        if i%2==0:
            s=s+i
    print("zad 1:",s)
zad1(l)
def zad2(l):
    l = [randrange(0, 11) for i in range(20)]
    print(l)
    print("zad 2:",max(l))
zad2(l)
def zad3(l):
    l = [randrange(4, 17) for i in range(20)]
    print(l)
    s=0
    il=0
    for i in l:
        if i%2!=0:
            s=s+i
            il=il+1
    print("zad 3:",s/il)
zad3(l)
def zad4(l):
    l=[randrange(0, 101) for i in range(20)]
    print(l)
    a=sorted(l)
    minn1=a[0]
    minn2=a[1]
    print("zad 4:",minn1,minn2)
zad4(l)
def zad5(l):
    a = randrange(0, 101)
    for i in range(20):
        a+=1
        l.append(a)
    print("zad 5:",l)
zad5(l)
def zad6(l):
    l = [randrange(0, 101) for i in range(10)]
    print("lista A:",l)
    m = [randrange(0, 101) for j in range(10)]
    print("lista B:",m)
    for i in range(10):
        a=l[i]+m[i]
        n.append(a)
    print("lista C:",n)
zad6(l)
def zad7(l):
    ile=0
    l = [randrange(0, 11) for i in range(30)]
    print("zad 7 lista:", l)
    for i in range(len(l)-1):
        if l[i]==l[i+1]:
            ile=ile+1
    print("zad 7, tyle par:",ile)
zad7(l)
def zad8(l):
    ile=0
    l = [randrange(0, 5) for i in range(30)]
    print(l)
    for i in range(len(l)-1):
        if l[i] == 1 and l[i + 1] == 2 and l[i + 2] == 3:
            ile=ile+1
    print("zad 8:",ile)
zad8(l)
def zad9(l):
    maxx=-1000
    l = [randrange(0, 11) for i in range(20)]
    print(l)
    for i in range(20):
        a=l.count(l[i])
        if a>maxx:
            maxx=a
            b=l[i]
    print("zad 9:",b)
zad9(l)
def zad10(l):
    l=[randrange(10, 20) for i in range(10)]
    print(l)
    il10=0
    cyfry10 =[]
    for i in range(10):
        a=l[i]
        while a > 0:
            il10 += a%10
            a = a // 10
        cyfry10.append(il10)
        il10 = 0
    print("zad 10:",cyfry10)
zad10(l)
def zad11(l):
    ile=0
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    ile = 0
    for i in l:
        if i % 2 == 0:
            ile=ile+1
    print("zad 11:",ile)
zad11(l)
def zad12(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    print("zad 12:",max(l)-min(l))
zad12(l)
def zad13a(l):
    s=0
    il=8
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    a = max(l)
    b= min(l)
    l.remove(a)
    l.remove(b)
    for i in l:
            s=s+i
    print("zad 13 a):",s/il)
zad13a(l)
def zad13b(l):
    s=0
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    a= min(l)
    b= max(l)
    ilenaj = l.count(a)
    ilenajw= l.count(b)
    s=sum(l) - ilenaj * a - ilenajw * b
    srednia=s/(len(l)-ilenaj-ilenajw)
    print("zad 13b:",srednia)
zad13b(l)
def zad14(l):
    s=0
    l = [randrange(0, 21) for i in range(10)]
    print(l)
    jest = False
    for i in l:
        if i == 13:
            jest=True
        if not jest:
            s+=i
        else:
            wystapila_13 = False
    print("zad 14:",s)
zad14(l)
def zad15(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    wynik = False
    for i in range(len(l) - 1):
        if l[i] == 2 and l[i + 1] == 2:
            wynik = True
    print("zad 15:",wynik)
zad15(l)
def zad16(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    if 1 in l and 3 not in l :
        wynik=True
    else:
        wynik=False
    print("zad 16:",wynik)
zad16(l)
def zad17(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    dw = 0
    for i in l:
        if i == 2:
            dw += 2
    if dw == 8:
        wynik=True
    else:
        wynik=False
    print("zad 17:",wynik)
zad17(l)
def zad18(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    jedynki=0
    czworki=0
    for j in l:
        if j == 1:
            jedynki += 1
    for k in l:
        if k == 4:
            czworki += 1
    if jedynki > czworki:
        wynik = True
    if czworki > jedynki:
        wynik = False
    if jedynki == czworki:
        wynik = "równo!"
    print("zad 18:",wynik)
zad18(l)
def zad19(l):
    l = [randrange(0, 11) for i in range(11)]
    print(l)
    wynik = True
    for i in range(len(l)):
        if l[i] != 1 and l[i] != 4:
            wynik = False
            break
    print("zad 19:",wynik)
zad19(l)
def zad20(l):
    l = [randrange(0, 31) for i in range(100)]
    print(l)
    if 1 and 4 in l:
        wynik=False
    else:
        wynik=True
    print("zad 20:",wynik)
zad20(l)
def zad21(l):
    l = [randrange(0, 11) for i in range(10)]
    a=int(input("podaj liczbę od 0 do 10:"))
    print(l)
    if a in l:
        wynik=True
    else:
        wynik=False
    print("zad 21:",wynik)
zad21(l)
def zad22(l):
    wynik=False
    wynik_dwojki=False
    wynik_czworki=False
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    for i in range(len(l) - 1):
        if l[i] == 2 and l[i + 1] == 2:
            wynik = True
        if l[i] ==4 and l[i + 1] ==4:
            wynik = True
            if (wynik_dwojki and not wynik_czworki) or (wynik_czworki and not wynik_dwojki):
                wynik = True
            else:
                wynik = False
    print("zad 22:",wynik)
zad22([l])
def zad23(l):
    l= [randrange(0, 16) for i in range(100)]
    m = [randrange(0, 16) for i in range(100)]
    print(l)
    print(m)
    zliczone = 0
    for i in range(len(l)-1):
        roznica = l[i]-m[i]
        if -2<=roznica<=2 and l[i]!=m[i]:
            zliczone+=1
    print("zad 23:", zliczone)
zad23(l)
def zad24(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    for i in range(len(l)-1):
        if l[i]==7 and l[i+1]==7:
            wynik=True
        if l[i] == 7 and l[i +2] == 7:
            wynik=True
        else:
            wynik=False
    print("zad 24:",wynik)
zad24(l)
def zad25(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    if l[0]==1 and 2 in l:
        wynik=True
    else:
        wynik=False
    print("zad 25:",wynik)
zad25(l)
def zad26(l):
    l = [randrange(0, 11) for i in range(10)]
    print(l)
    a=int(input("podaj wartość którą chcesz usunąć i jest w liście"))
    while a not in l:
        a=int(input("podaj inną wartość która występuje w licsbie"))
    l.remove(a)
    print("zad 26:",l)
zad26(l)
