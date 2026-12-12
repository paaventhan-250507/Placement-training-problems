n, m = map(int, input().split())
a = []
b = []
if n > 0:
    a = list(map(int, input().split()))
if m > 0:
    b = list(map(int, input().split()))
c = []
for i in a:
    c.append(i)
for i in b:
    c.append(i)
print(*c)
