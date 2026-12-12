# Matura 2020

with open ("liczby2020.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]
    l = [int(el) for el in l]
    print(l)

def zad1(l):
    np=0
    for i in l:
        if i%2!=0:
            np=np+1
    print(np)
zad1(l)

def zad2(l):

    for liczba in l:
        pom=liczba
        s=0
        while pom>0:
            s=s+(pom%10)
            pom=pom//10

        if s==11:
            print(liczba)
zad2(l)
def pierwsza(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d=d+1
    return True

def zad3(l):
    p=[]
    for i in l:
        if pierwsza(i):
            if 4000 <= i <= 5000:
                p.append(i)
    print(p)
zad3(l)
