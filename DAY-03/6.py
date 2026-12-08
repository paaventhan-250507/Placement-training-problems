age=int(input())
ticket_price=float(input())
if age < 12:
    discount_percent=50
elif age<=25:
    discount_percent=20
elif age<=59:
    discount_percent=0
else:
    discount_percent=30
discount=(discount_percent/100)*ticket_price
final_price=ticket_price-discount
print("Discount: Rs.", discount)
print("Final Ticket Price: Rs.", final_price)
