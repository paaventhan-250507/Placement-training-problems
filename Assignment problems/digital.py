n = input()
if len(n) == 6 and n.isdigit():
    total = 0
    even = 0
    for i in n:
        d = int(i)
        total += d
        if d % 2 == 0:
            even += 1
    if total % 3 == 0 and n[0] != n[-1] and even >= 2:
        print("Valid Transaction ID")
    else:
        print("Invalid Transaction ID")
else:
    print("Invalid Transaction ID")
