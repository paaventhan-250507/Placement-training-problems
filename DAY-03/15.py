age=int(input())
if age<18:
  print("Not Eligible")
elif age>18 and age<30:
  print("Premium: Rs. 5000")
elif age>31 and age<45:
  print("Premium: Rs. 7000")
elif age>46 and age<60:
  print("Premium Rs. 10,000")
else:
  print("Not Eligible")
