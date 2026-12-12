# Sieve of Eratosthenes - finding prime numbers


def sito():
    n=26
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
print(sito())

l=[1,2,3,4,5,6,7,8,9,10]


def spr(l):
    s=sito()
    ile=0
    for i in l:
        if s[int(i)]==0:
            ile=ile+1
    return ile
print(spr(l))
