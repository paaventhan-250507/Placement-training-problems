import math
start,end=map(int,input().split())
ind=False
for num in range(start,end+1):
  temp=num
  fact_sum=0
  while num>0:
    digit=num%10
    fact_sum=fact_sum+math.factorial(digit)
    num=num//10
  if fact_sum==temp and temp!=0:
    ind=True
    print(temp,end=" ")
if ind==False:
  print(-1)
