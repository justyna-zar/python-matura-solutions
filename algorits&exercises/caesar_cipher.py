# Caesar cipher (uppercase letters)

k=int(input("podaj k:"))
s=input("podaj s:")
def zcezar(k,s):
    w=" "
    k=k%26
    for i in s:
        if ord(i)+k<=90:
            w+=chr(ord(i)+k)
        else:
            w+=chr(ord(i)+k-26)
    return w
print(zcezar(k,s))
