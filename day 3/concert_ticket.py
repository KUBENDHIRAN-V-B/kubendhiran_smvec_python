amt = int(input("enter the amount: "))
if amt == 18000:
    print("Premium ticket booked")
elif amt == 10000:
    print("Diamond ticket booked")
elif amt == 7500:
    print("Platinum ticket booked")
elif amt == 5000:
    print("Gold ticket booked")
elif amt == 2000:
    print("Silver ticket booked")
elif amt == 0:
    print("Free entry")
else:
    print("no ticket available for this amount")

