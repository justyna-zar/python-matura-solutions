# Matura 2016 (basic level) - tasks on dane4.txt

with open("dane4.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]
    l = [int(el) for el in l]
    print(l)

def pierwsza(n):
    if n<=1:
        return False
    d=2
    while d*d<=n:
        if n%d==0:
            return False
        d=d+1
    return True
pierwsza(25)
def zada(l):
    s=0
    for liczba in l:
        if pierwsza(liczba):
            s=s+1
    print("1.", s)
zada(l)


def zadb(l):
    pierwsze=[]
    for liczba in l:
        if pierwsza(liczba):
            pierwsze.append(liczba)
    print(max(pierwsze), min(pierwsze))
zadb(l)

def zadc(l):
    s=0
    for i in range(1, len(l)):
        a=l[i]
        b=l[i-1]
        if pierwsza(a) and pierwsza(b) and (a-b==2 or b-a==2):
            print(a,b)
            s=s+1
    print(s)
zadc(l)
