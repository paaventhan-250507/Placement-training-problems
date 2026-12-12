n = input()
count = [0] * 10

for i in n:
    count[int(i)] += 1

max_count = max(count)

for i in range(10):
    if count[i] == max_count:
        print(i)
        break
