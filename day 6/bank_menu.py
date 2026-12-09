balance = 1000
while True:
    action = input("Enter (deposit/withdraw/balance/exit): ").strip().lower()
    match action:
        case "deposit":
            amount = int(input("Enter amount: "))
            if amount > 0:
                balance += amount
            else:
                print("Invalid Amount")
        case "withdraw":
            amount = int(input("Enter amount: "))
            if 0 < amount <= balance:
                balance -= amount
            else:
                print("Invalid or Insufficient Balance")
        case "balance":
            print("Balance:", balance)
        case "exit":
            break
        case _:
            print("Invalid Input")
