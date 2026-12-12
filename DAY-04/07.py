num=int(input())
temp=num
count=0
while num>0:
  num=num//10
  count=count+1
num=temp
armgnum=0
while num>0:
  digit=num%10
  armgnum=armgnum+(digit**count)
  num=num//10
print("Armstrong Number" if temp==armgnum else "Not Armstrong Number")
