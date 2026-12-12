size=int(input())
li=list(map(int,input().split()))
oplist=list(input().split())
if oplist[0]=='D':
  index=int(oplist[1])
  li.pop(index)
elif oplist[0]=='U':
  index=int(oplist[1])
  val=int(oplist[2])
  li[index]=val
  
if len(li)==0:
    print("EMPTY")
else:
  print(*li)
