# Matura 2017 (extended level) - grayscale image analysis (brightest/darkest pixel, symmetry, contrast)

with open("dane.txt", "r") as plik:
    l = plik.readlines()
    l = [el.strip() for el in l]

obraz = []
for w in l:
    el=w.split()
    liczby = []
    for el in el:
        liczby.append(int(el))
    obraz.append(liczby)


def zad1(obraz):
    najjasniejszy=0
    najciemniejszy=255

    for w in obraz:
        if max(w) > najjasniejszy:
            najjasniejszy = max(w)
        if min(w) < najciemniejszy:
            najciemniejszy = min(w)

    print(najjasniejszy, najciemniejszy)
zad1(obraz)


def zad2(obraz):
    m= 0
    for wiersz in obraz:
        s= True
        for i in range(160):
            lewy = wiersz[i]
            prawy = wiersz[319 - i]
            if lewy != prawy:
                s= False
        if s== False:
            m=m+ 1

    print(m)
zad2(obraz)


def zad3(obraz):
    ile= 0

    for w in range(200):
        for k in range(320):
            aktualny = obraz[w][k]
            sasiedzi = []

            if w > 0:
                sasiedzi.append(obraz[w - 1][k])
            if w < 199:
                sasiedzi.append(obraz[w + 1][k])
            if k > 0:
                sasiedzi.append(obraz[w][k - 1])
            if k < 319:
                sasiedzi.append(obraz[w][k + 1])

            kontrastowy = False
            for s in sasiedzi:
                if aktualny - s > 128 or s - aktualny > 128:
                    kontrastowy = True

            if kontrastowy == True:
                ile=ile + 1

    print(ile)
zad3(obraz)
