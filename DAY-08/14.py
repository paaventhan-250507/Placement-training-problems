n = int(input())
a = list(map(int, input().split()))
positive = []
negative = []
for i in a:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
print(*positive)
print(*negative)
