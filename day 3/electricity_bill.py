units = int(input("Enter no. of units consumed: "))

if units <= 0:
    print("Units must be positive")
elif units <= 100:
    print(units * 2)
elif units <= 200:
    print((units - 100) * 3 + 200)
elif units <= 300:
    print((units - 200) * 4 + 500)
else:
    print((units - 300) * 7 + 900)
