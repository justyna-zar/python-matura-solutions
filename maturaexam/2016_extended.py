# Matura 2016 (extended level) - tasks on dane_6_1.txt

with open("dane_6_1.txt", "r") as plik:
    l = plik.readlines()
    l = [el.strip() for el in l]



def zad1(l):
    m=[]
    klucz = 107 % 26
    for slowo in l:
        n= ""
        for litera in slowo:
            kod = ord(litera)
            nkod=kod + klucz
            if nkod> 90:
                nkod= nkod-26
            lit=chr(nkod)
            n= n+lit
        m.append(n)
    print(m)
zad1(l)

def zad2(l):
    m=[]
    for wiersz in l:
        el= wiersz.split()
        szyfrogram=el[0]
        klucz = int(el[1]) % 26
        odszyfrowane = ""
        for litera in szyfrogram:
            kod=ord(litera)
            nkod= kod-klucz
            if nkod< 65:
                nkod=nkod + 26
            nlitera= chr(nkod)
            odszyfrowane = odszyfrowane+nlitera
        m.append(odszyfrowane)
    print(m)
zad2(l)


def zad3(l):
    m= []
    for wiersz in l:
        el= wiersz.split()
        slowo = el[0]
        szyfrogram = el[1]

        klucz = ord(szyfrogram[0]) - ord(slowo[0])
        if klucz < 0:
            klucz = klucz + 26
        bledne=False
        dlugosc=len(slowo)

        for i in range(dlugosc):
            aklucz = ord(szyfrogram[i]) - ord(slowo[i])
            if aklucz < 0:
                aklucz = aklucz + 26

            if aklucz != klucz:
                bledne = True
        if bledne == True:
           m.append(slowo)
    print(m)
zad3(l)
