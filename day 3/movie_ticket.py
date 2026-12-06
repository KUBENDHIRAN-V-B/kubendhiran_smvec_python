age = int(input("Enter your age: "))
tic_price = 200

if age < 0:
    print("Invalid age")
elif age < 12:
    print("50% discount")
    print("The ticket price is:", tic_price * 0.5)
elif age <= 25:
    print("20% discount")
    print("The ticket price is:", tic_price * 0.8)
elif age < 60:
    print("No discount")
    print("The ticket price is:", tic_price)
else:
    print("30% discount")
    print("The ticket price is:", tic_price * 0.7)
