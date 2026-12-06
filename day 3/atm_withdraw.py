balance = 10000
min_bal = 1000
withdraw = int(input("Enter the amount to withdraw: "))

if withdraw <= 0:
    print("Amount must be positive")
elif withdraw % 100 != 0:
    print("Please enter the amount in multiples of 100")
elif withdraw > balance:
    print("Insufficient balance")
elif balance - withdraw < min_bal:
    print("Insufficient balance: minimum balance of 1000 must be maintained")
else:
    balance -= withdraw
    print("Please collect your cash")
    print("Your remaining balance is:", balance)
