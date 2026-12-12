# Binary string tasks from binarne.txt

f=open("binarne.txt").read()
l=f.split("\n")
print(l)
def zad1():
    cc= 0
    naj= ''
    for i in l:
        if len(i) % 2 == 0:
            half = len(i) // 2
            if i[:half] == i[half:]:
                cc+= 1
                if len(i) > len(naj):
                    naj= i
    print(cc, len(naj))
zad1()
def zad2():
    a =0
    b =0
    for i in l:
        wynik = True
        for j in range(0, len(i), 4):
            s = i[j:j + 4]
            if int(s, 2) > 9:
                wynik = False
                break

        if not wynik:
            a += 1
            if b == 0:
                b = len(i)
            elif len(i) < b:
                b = len(i)
    print(a,b)
zad2()
def zad3():
    v= 0
    b = ""
    for i in l:
        if len(i) > 0:
            d= int(i, 2)
            if d <= 65535:
                if d > v:
                    v= d
                    b=i
    print(v,b)
zad3()
