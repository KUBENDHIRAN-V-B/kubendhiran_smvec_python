bal = 2000
price = int(input("enter the price: "))
if price > bal:
    print("insufficient balance")
elif price <= 0:
    print("invalid price")
else:
    print("payment successful")
