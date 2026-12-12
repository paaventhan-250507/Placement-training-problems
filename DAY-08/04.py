li=list(map(int,input().split()))
print(sum(li))
res=1
for i in li:
  res*=i
print(res)
