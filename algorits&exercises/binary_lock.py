# Binary lock puzzle - decimal to binary and checking conditions

x=int(input())
def z10_nadowolny(x):
    w= ""
    while x>0:
        w=str(x % 2)+w
        x = x//2
    return w


def warunki(w):
    l = list(w)
    a= l.index('1')
    if a== 0 or l[a - 1] != '0':
        return "zamknięte"
    suma_bitow = l.count('1')
    if suma_bitow % 2!=0:
        return "zamknięte"
    if not (2 <= suma_bitow <= 10):
        return "zamknięte"
    return "otwarte"

w = z10_nadowolny(x)
print(w)
print(warunki(w))
