n = int(input())

while n > 9:
    s = 0

    while n > 0:
        r = n % 10
        s += r
        n //= 10

    n = s

if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")
