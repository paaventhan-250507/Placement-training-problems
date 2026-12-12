n = int(input())
a = set(map(int, input().split()))

missing = set(range(1, n + 1)) - a

print("{" + ", ".join(map(str, sorted(missing))) + "}")
