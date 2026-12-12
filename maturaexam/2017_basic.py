# Matura 2017 (basic level)

with open ("liczby.txt", "r") as plik:
    l=plik.readlines()
    l=[el.split() for el in l ]
    print(l)

def zad1(l):
    s=0
    for kawalek in l:
        a=int(kawalek[0])
        b = int(kawalek[1])
        c = int(kawalek[2])
        if a<b and b<c:
            s=s+1
    print(s)
zad1(l)

def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def zad2(l):
    s= 0
    for kawalek in l:
        a = int(kawalek[0])
        b = int(kawalek[1])
        c = int(kawalek[2])
        trojka= nwd(nwd(a, b), c)
        s=s+trojka
    print(s)
zad2(l)

def zad3(l):
    ile= 0
    s_w=[]
    for kawalek in l:
        s= 0
        for liczba in kawalek:
            for cyfra in liczba:
                s+= int(cyfra)
        s_w.append(s)
        if s== 35:
            ile+= 1
    maxi= max(s_w)
    ile_razy= s_w.count(maxi)
    print(ile, maxi, ile_razy)
zad3(l)
