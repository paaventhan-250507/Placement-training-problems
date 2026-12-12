l, r = map(int, input().split())

a = []

for n in range(l, r + 1):
    s = 0

    for i in range(1, n):
        if n % i == 0:
            s += i

    if s == n:
        a.append(n)

if len(a) > 0:
    print(*a)
else:
    print("No perfect numbers")
