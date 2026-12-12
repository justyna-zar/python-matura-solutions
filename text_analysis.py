# Text analysis tasks (length, character counts, substrings)

s = input()
def zad1(s):
    print("1.",len(s))
zad1(s)

def zad2(s):
    c=[]
    wynik=[]
    for i in s:
        if i not in c:
            c.append(i)
    for j in c:
        wynik.append((j, s.count(j)))
    print("2.",wynik)
zad2(s)
def zad3(s):
    l = []
    l1 = []
    empty = []
    if len(s) > 1:
        l = s[0:2]
        l1 = s[-2::]
        y = l + l1
        ''.join(y)
        print(y)
    else:
        print("3.", empty)
zad3(s)
def zad4(s):
    a=s[0]
    b=a
    for i in s[1:]:
        if i== a:
            b=b+ '$'
        else:
            b=b+i
    print("4.",b)
zad4(s)
def zad5(s):
    p=input()
    s1=p[:2]+s[2:]
    s2=s[:2]+p[2:]
    b=' '.join([s1,s2])
    print("5.",b)
zad5(s)
def zad6(s):
    if s[-3:]=='ing':
        s=s+'ly'
    else:
        s=s+'ing'
    print("6.",s)
def zad7(s):
    w=s.split()
    for i in range(len(w)-1):
        if w[i]== 'not' and w[i+1]== 'poor':
            w[i]='good'
            w[i+1]=''
    l=' '.join(w)
    print("7.",l)
zad7(s)
def zad8(s):
    slowa= s.split()
    najdluzszy=''
    dlugosc_najdluzszego=0
    for i in slowa:
        if len(i)> dlugosc_najdluzszego:
            najdluzszy=i
            dlugosc_najdluzszego= len(i)
    print("8.", najdluzszy, dlugosc_najdluzszego)
zad8(s)
def zad9(s):
    n=int(input())
    if n < 0 or n >= len(s):
        return False
    s1=s[:n]+s[n+1:]
    print("9.",s1)
zad9(s)
def zad10(s):
    a=s[0]
    b=s[-1]
    s1=b+ s[1:-1] + a
    print("10.",s1)
zad10(s)
