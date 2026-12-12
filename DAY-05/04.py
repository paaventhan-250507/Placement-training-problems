n = input()
count = [0] * 10

for i in n:
    count[int(i)] += 1

found = -1

for i in range(9, -1, -1):
    if count[i] >= 2:
        found = i
        break

print(found)
