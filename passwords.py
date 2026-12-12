# Password tasks from hasla.txt (even/odd length, palindromes, character codes)

f=open("hasla.txt").read()
l=f.split("\n")
l.pop()
print(l)

def zada(l):
    p,np=0,0
    for i in l:
        if len(i)%2==0:
            p+=1
        else:
            np+=1
    print("parzyste:",p)
    print("mieparzyste:", np)
zada(l)
print("zad2:",)
def zadb(l):

    for i in l:
        if i == i[::-1]:
            print(i, end=", ")
zadb(l)
print()
print("zad3:")
def zadc(l):

    for i in l:
        for j in range(1,len(i)):
            if ord(i[j])+ord(i[j-1])==220:
                print(i, end=", ")
zadc(l)
