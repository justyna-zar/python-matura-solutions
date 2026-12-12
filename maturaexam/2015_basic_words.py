# Matura 2015 (basic level) - word tasks from slowa.txt / nowe.txt

with open("slowa.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]

with open("nowe.txt", "r") as plik:
    m=plik.readlines()
    m=[el.strip() for el in m]


def zad1(l):
    for i in range(1, 13):
        s=0
        for el in l:
            if len(el)==i:
                s=s+1
        print(i, s)
zad1(l)


def zad2a(l, glowne):
    for slowo in l:
        p=slowo[::-1]
        ile1=0
        ile2=0
        for ile in glowne:
            if ile==slowo:
                ile1=ile1+1
            elif ile==p:
                ile2=ile2+1
        print(slowo, ile1, ile2)
zad2a(m, l)
