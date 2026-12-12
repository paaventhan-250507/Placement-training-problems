size=int(input())
li=list(map(int,input().split()))
minval=li[0]
maxval=li[0]
for i in range(1,size) :
  if li[i]>maxval:
    maxval=li[i]
  if li[i]<minval:
    minval=li[i]
    
print(maxval,minval)
