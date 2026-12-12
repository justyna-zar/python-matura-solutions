# Horner's method - converting a number from any base to decimal

x=input()
p=int(input())

def horner(x,p):
    h=0
    for i in x:
        if ord(i)<65:
            h=h*p+ord(i)-48
        else:
            h=h*p+ord(i)-55
    print(h)
horner(x,p)
