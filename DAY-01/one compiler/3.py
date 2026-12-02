a, b = map(int, input().split())
print(a + b)
print(a - b)
print(a * b)
q = abs(a) // abs(b)
if (a < 0) != (b < 0):
    q = -q
print(q)
print(a - q * b)
