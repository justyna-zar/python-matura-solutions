# Matura 2018 (extended level) - signal analysis from sygnaly.txt

with open("sygnaly.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]
#print(l)

def zad1(l):
    s=""
    for i in range(39,len(l),40):
        s=s+l[i][9]
    print(s)
zad1(l)


def zad2(l):
    s=""
    ile=0
    for el in l:
        r=len(set(el))
        if r>ile:
            ile=r
            s=el
    print(s, ile)
zad2(l)

def zad3(l):
    s= []
    for slowo in l:
        if ord(max(slowo)) - ord(min(slowo)) <= 10:
            s.append(slowo)
    print(s)
zad3(l)
