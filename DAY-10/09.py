n = int(input())
d = {}

for i in range(n):
    name, mark = input().split()
    d[name] = int(mark)

passed = set()
failed = set()

for name in d:
    if d[name] >= 50:
        passed.add(name)
    else:
        failed.add(name)

print("Passed: {" + ", ".join("'" + x + "'" for x in sorted(passed)) + "}")
print("Failed: {" + ", ".join("'" + x + "'" for x in sorted(failed)) + "}")
