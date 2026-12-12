# Matura 2015 (extended level)

with open ("liczby2015pr.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]
    print(l)

def zad1(l):
    s=0
    for liczba in l:
        if liczba.count("0")>liczba.count("1"):
            s=s+1
    print(s)
zad1(l)

def zad2(l):
    d=0
    o=0
    for liczba in l:
        if liczba[-1]=="0":
            d=d+1
        if liczba[-1]=="0" and liczba[-2]=="0" and liczba[-3]=="0":
            o=o+1
    print(d,o)
zad2(l)

def zad3(l):
    m = [int(el) for el in l]
    a=max(m)
    b=min(m)
    print(m.index(a), m.index(b))
zad3(l)
