ebs=int(input())
ex=int(input())
if ex>10:
  bonus=ebs*0.20
elif ex>=6 and ex<=10:
  bonus=ebs*0.15
elif ex>=3 and ex<=5:
  bonus=ebs*0.10
elif ex<3:
  bonus=ebs*0.05
print(f"Bonus: Rs. {bonus}")
print(f"Final Salary: Rs. {bonus+ebs}")
