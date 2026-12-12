s = input().lower()
word = input().lower()

count = 0
words = ""

for ch in s:
    if ch.isalnum():
        words += ch
    else:
        if words == word:
            count += 1
        words = ""

if words == word:
    count += 1

if count > 0:
    print("Found: Yes")
else:
    print("Found: No")

print("Occurrences:", count)
