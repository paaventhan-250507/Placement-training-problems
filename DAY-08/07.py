num=int(input())
li=list(map(int,input().split()))
even=[x for x in li if x%2==0]
odd=[x for x in li if x%2!=0]
if even:
  print("Even:",*even)
else:
  print("Even: NONE")
if odd:
  print("Odd:",*odd)
else:
  print("Odd: NONE")
