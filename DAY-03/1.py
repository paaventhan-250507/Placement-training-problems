purchase_amount=float(input())
discount=0 
if purchase_amount>10000:
  discount=purchase_amount*0.20
elif purchase_amount>=5000 and purchase_amount<=10000:
  discount=purchase_amount*0.10
elif purchase_amount>=2000 and purchase_amount<=4999:
  discount=purchase_amount*0.05
  
finalbill=purchase_amount-discount
print(f"Discount Amount: {discount:.2f}")
print(f"Final Bill: {finalbill:.2f}")

  
