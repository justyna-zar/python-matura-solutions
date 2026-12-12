# Number guessing game (1-999) with hints and attempt counter

from random import randrange
a=randrange(1,1000)
b=0
i=0
while b!=a:
    i=i+1
    b=int(input())
    if b>a:
        print("liczba za duza")
    if b<a:
        print("liczba za malo")
    if a==b:
        print("sukces!")
print("liczba prob:",i)
