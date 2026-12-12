string=input()
res=""
for ch in string:
  if ch not in res:
    res=res+ch
print(res)
