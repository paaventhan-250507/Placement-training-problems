size=int(input())
li=list(map(int,input().split()))
element=int(input())
list2=[]
for i in li:
  if element!=i:
    list2.append(i)
print(*list2)
