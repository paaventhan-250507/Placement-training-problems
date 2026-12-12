s = input()
count = 0

for i in range(len(s)):
    if s[i] != ' ' and s[i] != '\t':
        if i == 0 or s[i-1] == ' ' or s[i-1] == '\t':
            count += 1

print(count)
