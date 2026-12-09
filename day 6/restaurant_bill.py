items = {'idly': 45, 'dosa': 55, 'biryani': 100, 'parotta': 30}
print("MENU:")
orders = []
for item, price in items.items():
    print(item, "-", price)

total = 0
while True:
    choice = input("Enter item (or 'exit'): ").strip().lower()
    if choice == "exit":
        break
    if choice not in items:
        print("Item not available")
        continue
    qty = int(input("Enter quantity: "))
    if qty <= 0:
        print("Quantity must be positive")
        continue
    orders.append(choice)
    total += items[choice] * qty

print("Orders:", orders)
print("Total Bill:", total)
