bal = 1000
deposit = int(input("deposit amount: "))
bal += deposit
withdraw = int(input("withdraw amount: "))
bal -= withdraw
bal *= 2
accounts = int(input("enter no. of accounts: "))
if accounts > 0:
    bal //= accounts
    print("final balance:", bal)
else:
    print("number of accounts must be positive")
