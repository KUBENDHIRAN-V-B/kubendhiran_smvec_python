print('''Menu
choice Item            Price

1.     Pizza           250 rupees
2.     Burger          120 rupees
3.     Sandwich        100 rupees
4.     Pasta           180 rupees
5.     exit
''')
price = 0
cart = []
c = True
while c:
    choice = int(input("enter your choice from the menu: "))

    match choice:
        case 1:
            qty = int(input("enter the quantity: "))
            price += qty * 250
            cart.append("pizza")
        case 2:
            qty = int(input("enter the quantity: "))
            price += qty * 120
            cart.append("burger")
        case 3:
            qty = int(input("enter the quantity: "))
            price += qty * 100
            cart.append("sandwich")
        case 4:
            qty = int(input("enter the quantity: "))
            price += qty * 180
            cart.append("pasta")
        case 5:
            c = False
        case _:
            print("invalid choice")
print("total:", price)
print("Cart:", cart)
