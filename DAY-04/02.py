n=abs(int(input()))

even_sum=0
odd_sum=0
while n>0:
  digit=n%10
  if digit%2==0:
    even_sum=even_sum+digit
  else:
    odd_sum=odd_sum+digit
  n=n//10
print(f"Sum of even digits=" +str(even_sum))
print(f"Sum of odd digits=" +str(odd_sum))
