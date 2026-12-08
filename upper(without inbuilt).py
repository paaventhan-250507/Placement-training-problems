string=input()
#print(string.upper())
#upper-->lower 65-->97-->+32
#lower-->upper 97-->65-->-32
res=""
for ch in string:
    asciich=ord(ch)
    if asciich>=97 and asciich<=122:
        asciich=asciich-32
        res=res+chr(asciich)
    else:
        res=res+ch
print(res)
