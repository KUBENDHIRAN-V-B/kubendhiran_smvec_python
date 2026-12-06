amt = int(input("enter: "))
balance = 10000

print(("invalid", "valid")[0 < amt <= balance and amt % 500 == 0])

