# Matura 2018 (basic level)

with open ("liczby2018.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]

    print(l)

def zad1(l):
    l = [int(el) for el in l]
    parzyste=[]
    for liczba in l:
        if liczba%2==0:
            parzyste.append(liczba)
    print(max(parzyste))
zad1(l)

def zad2(l):
    palindromy = []
    for liczba in l:
        if liczba == liczba[::-1]:
            palindromy.append(liczba)
    print(palindromy)
zad2(l)

def zad3(l):
    liczby_suma_powyzej_30 = []
    laczna_suma_wszystkich_cyfr = 0
    for liczba in l:
        suma_cyfr=0
        for cyfra in liczba:
            suma_cyfr+=int(cyfra)
        laczna_suma_wszystkich_cyfr+=suma_cyfr
        if suma_cyfr>30:
            liczby_suma_powyzej_30.append(liczba)

    print(liczby_suma_powyzej_30, laczna_suma_wszystkich_cyfr)
zad3(l)
