# Matura 2013 - tasks on strings from napisy.txt

#MATURA 2013
with open("napisy.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]

print(l)

def zad1(l):
    parzyste=0
    for el in l:
        if len(el)%2==0:
            parzyste+=1
    print(parzyste)
zad1(l)

def zad2(l):
    m=0
    for el in l:
        if el.count("1")==el.count("0"):
            m+=1
    print(m)
zad2(l)

def zad3(l):
    z=0
    j=0

    for el in l:
        if "1" not in el:
            z+=1
        if "0" not in el:
            j+=1
    print(z,j)
zad3(l)

def zad4(l):
    dlugosc=[0]*17
    for el in l:
        i=len(el)
        dlugosc[i] = dlugosc[i]+1
    print(dlugosc)
zad4(l)
