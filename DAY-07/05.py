s = input()

if len(s) > 4:
    print("*" * (len(s) - 4) + s[-4:])
else:
    print(s)
