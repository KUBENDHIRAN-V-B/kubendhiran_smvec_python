a = float(input("Enter a price: "))
b = int(input("Enter a quantity: "))
c = float(input("Enter a discount (%): "))

total = a * b
discount = total * (c / 100)
print("Total:", total)
print("Discount:", discount)
print("Discounted price:", total - discount)