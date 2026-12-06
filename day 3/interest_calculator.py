amt = int(input("enter the amount: "))
if amt >= 500000:
    ist = amt * 0.08
elif amt >= 200000:
    ist = amt * 0.06
elif amt >= 50000:
    ist = amt * 0.04
else:
    ist = amt * 0.02

print("interest:", ist)
