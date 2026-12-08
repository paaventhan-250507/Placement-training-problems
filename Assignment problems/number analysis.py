l, r = map(int, input().split())
count3 = 0
count5 = 0
total = 0
numbers = []
for i in range(l, r + 1):
    if i % 3 == 0 and i % 5 == 0:
        numbers.append(i)
        total += i
    elif i % 3 == 0:
        count3 += 1
    elif i % 5 == 0:
        count5 += 1
print("Numbers:", *numbers)
print("Count Divisible by 3 Only:", count3)
print("Count Divisible by 5 Only:", count5)
print("Sum Divisible by Both:", total)
