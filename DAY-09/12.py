max_sum = -1
answer = 1
for i in range(1, 5):
    marks = list(map(int, input().split()))
    total = sum(marks)
    if total > max_sum:
        max_sum = total
        answer = i
print(answer)
