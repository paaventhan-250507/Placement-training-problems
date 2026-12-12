s=input()
length=len(s)
s.split()
vowels = 0
consonants = 0
for ch in s.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
print(vowels, consonants)
