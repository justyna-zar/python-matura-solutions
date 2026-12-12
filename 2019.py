# Matura 2019 - tasks on dane.txt

with open ("dane.txt", "r") as plik:
    l=plik.readlines()
    l=[el.strip() for el in l]
print(l)

def zad1(l):
    k=0
    m=0

    for pesel in l:
        if int(pesel[9])%2==0:
            k=k+1
        else:
            m=m+1
    print(k,m)
zad1(l)

def zad2(l):
    s=0
    for pesel in l:
        if pesel[2]=='1' and pesel[3]=='1' or pesel[2]=='3' and pesel[3]=='1' :
            s=s+1
    print(s)
zad2(l)


def zad3(l):
    n=[]
    for pesel in l:
        if (int(pesel[0])*1 +int(pesel[1])*3 +int(pesel[2])*7+ int(pesel[3])*9+int(pesel[4])*1+int(pesel[5])*3+int(pesel[6])*7+int(pesel[7])*9+int(pesel[8])*1+int(pesel[9])*3+int(pesel[10]))%10!=0:
            n.append(pesel)
    print(n)
zad3(l)
