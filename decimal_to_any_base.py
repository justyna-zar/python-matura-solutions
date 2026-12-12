# Converting a decimal number to any base (incl. digits above 9)

x=int(input())
p=int(input())

def z10_dowolny(x,p):
    w=''
    while x>0:
        w=str(x%p)+w
        x=x//p
    print(w)
z10_dowolny(x,p)

def z1_dowolny_v2(x,p):
    w=""
    while x>0:
        if x%p<10:
            w=chr(x%p+48)+w
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w
print(z1_dowolny_v2(x,p))
