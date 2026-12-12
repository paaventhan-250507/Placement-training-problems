n = int(input())
d = {}

for i in range(n):
    emp_id, name = input().split()
    d[emp_id] = name

unique = set(d.values())

print(unique)
