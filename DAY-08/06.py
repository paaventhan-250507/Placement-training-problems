num=int(input())
li=list(map(int,input().split()))
pos=0
neg=0
zero=0
for i in li:
  if i>0:
    pos+=1
  elif i<0:
    neg+=1
  else:
    zero+=1
print(pos,neg,zero)
