unit=int(input())
amount=0
if unit>0 and unit<=100:
  amount=unit*2
elif unit>=101 and unit<=200:
  amount=200 + (unit-100)*3
elif unit>=201 and unit<=300:
  amount=200+300 +(unit-200)*5
elif unit>=300:
  amount=200+300+500 + (unit-300)*7
print(f"Electricity Bill: Rs. {amount}")
