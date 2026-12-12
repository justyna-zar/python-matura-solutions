# Using the sieve of Eratosthenes on numbers from liczby.txt

f=open("liczby.txt").read()
l=f.split("\n")
print(l)
l.pop()
def sito():
    n=1000001
    l1=[0]*n
    l1[0]=1
    l1[1]=1
    d=2
    while d*d<=n:
        if l1[d]==0:
            for i in range(d*d,n,d):
                l1[i]=1
        d=d+1
    return l1
def zad3(l):
    s = sito()
    ile = 0
    for i in l:
        if s[int(i)-1] == 0:
            ile = ile + 1
    return ile
print(zad3(l))
def zad4(l):
    s=sito()
    ile=0
    m=[]
    for i in l:
        lp=2
        ld=int(i)
        while lp<=ld:
            if s[int(i)] == 0:
                ile=ile+1
            m.append(ile)
            lp+=1
            ld-=1
    print(m)
zad4(l)
def z10_dowolny2(x,p):
    w=""
    while x>0:
        if x%p<10:
            w=chr(x%p+48)+w
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w
def zad5(l):
    l16 = [0]*16
    for i in l:
        i = z10_dowolny2(int(i),16)
        for j in i:
            if ord(j)<65:
                l16[int(j)]+=1
            else:
                l16[ord(j)-55]+=1
    for i in range(len(l16)):
        print(i,":",l16[i])
zad5(l)
