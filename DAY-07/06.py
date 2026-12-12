s = input()
words = s.split()

for i in range(len(words)):
    print(words[i][0].upper(), end="")
    if i < len(words) - 1:
        print(".", end="")
