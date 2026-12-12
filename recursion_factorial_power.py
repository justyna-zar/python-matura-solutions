# Recursion - factorial and power


n=int(input())
p=int(input())

def silnia_r(n):
    if n==0:
        return 1
    return n*silnia_r(n-1)
print(silnia_r(n))

def potega_r(n,p):
    if p==0:
        return 1
    return n*potega_r(n,p-1)
print(potega_r(n,p))
