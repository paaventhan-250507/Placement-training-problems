n = int(input())
a = list(map(int, input().split()))
for i in range(n):
    if a[i] not in a[:i]:
        count = 0
        for j in range(n):
            if a[i] == a[j]:
                count += 1
        print(a[i], "-", count, "times")
