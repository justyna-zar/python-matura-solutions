# Euclid's algorithm (subtraction and modulo versions, recursive and iterative) - GCD and LCM

a=int(input())
b=int(input())
def nwd1(a,b):
    while a!=b:
        if a>b:
            a=a-b
        else:
            b=b-a
    return a
print(nwd1(a,b))
def nwd2(a,b):
    while b!=0:
        r=a%b
        a=b
        b=r
    return a
print(nwd2(a,b))
def nww1(a,b):
    return(a*b)//nwd1(a,b)
print(nww1(a,b))
