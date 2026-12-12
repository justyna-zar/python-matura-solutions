# Counting prime factors of numbers from liczby.txt

f=open("liczby.txt").read()
l=f.split("\n")
l.pop(-1)
def zad1(l):
    m=[]
    for i in l:
        if i[0]==i[-1]:
            m.append(i)

    return m[0], len(m)
print(zad1(l))

def count_prime_factors(n):
    count = 0
    d = 2
    while n > 1:
        while n % d == 0:
            count += 1
            n //= d
        d += 1
        if d * d > n and n > 1:  # Jeśli n jest pierwsze
            count += 1
            break
    return count

f = open("liczby.txt").read()
l = f.strip().split("\n")

print(l)

def zad1(l):
    m = [i for i in l if i[0] == i[-1]]
    return m[0], len(m)

print(zad1(l))

def zamiana(n):
    count, d = 0, 2
    while n > 1:
        while n % d == 0:
            count += 1
            n //= d
        d += 1
        if d * d > n > 1:
            count += 1
            break
    return count

def zad2(h):
    max_d=0
    w=int(h[0])

    for num in h:
        num=int(num)
        factors=zamiana(num)
        if factors>max_d:
            max_d=factors
            w=num
    print(w, max_d)
zad2(l)

def trojka(x, y, z):
    return x % y == 0 and x % z == 0 and y % z != 0

def zad3(h):
    t= []
    for i in range(len(h)):
        for j in range(len(h)):
            for k in range(len(h)):
                if i != j and j != k and i != k:
                    x, y, z = int(h[i]), int(h[j]), int(h[k])
                    if trojka(x, y, z):
                        t.append((x, y, z))
    for m in t:
        print(t)
zad2(l)
zad3(l)
