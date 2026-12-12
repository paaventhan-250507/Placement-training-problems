li = []
for i in range(3):
    row = list(map(int, input().split()))
    li.append(row)
for i in range(3):
    for j in range(4):
        for k in range(j+1, 4):
            if li[i][j] > li[i][k]:
                li[i][j], li[i][k] = li[i][k], li[i][j]

for i in range(3):
    print(*li[i])
