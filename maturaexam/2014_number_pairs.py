# Matura 2014 - tasks on number pairs from pary_liczb.txt

#MATURA 2014
with open ("pary_liczb.txt", 'r') as plik:
    l=plik.readlines()
    l=[el.split() for el in l ]
    print(l)
def zad1(l):
    s=0
    for el in l:
        liczba1 =int(el[0])
        liczba2 =int(el[1])
        if liczba1 % liczba2 == 0 or liczba2 % liczba1 == 0:
            s+=1
    print("odpowiedz a", s)
zad1(l)



def nwd(a,b):
    while b>0:
        a, b = b, a % b
    return a
def zad2(l):
    s=0
    for el in l:
        liczba1 =int(el[0])
        liczba2 =int(el[1])
        if nwd(liczba1,liczba2)==1:
                s+=1
    print("odpowiedz b", s)
zad2(l)


def suma_cyfr(n):
    s=0
    for cyfra in n:
        s+=int(cyfra)
    return s

def zad3(l):
    s=0
    for el in l:
        liczba1 =(el[0])
        liczba2 =(el[1])
        s1=suma_cyfr(liczba1)
        s2=suma_cyfr(liczba2)
        if s1==s2:
            s+=1
    print("odpowiedz c", s)
zad3(l)
