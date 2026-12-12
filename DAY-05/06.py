n, k = map(int, input().split())

while True:
    n += 1
    count = 0

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i == n // i:
                count += 1
            else:
                count += 2

    if count == k:
        print(n)
        break
