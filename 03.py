b=int(input())
wa=int(input())
if wa<=0:
    print("Invalid withdrawal amount")
elif wa%100!=0:
    print("Withdrawal amount must be a multiple of 100")
elif wa>b:
    print("Insufficient balance")
elif (b-wa)<1000:
    print("Minimum balance of Rs. 1000 must be maintained")
else:
    remaining_balance=b-wa
    print(f"Remaining Balance: {remaining_balance}")
    

