a = int(input("Enter 1: "))
b = int(input("Enter 2: "))

x, y = abs(a), abs(b)
while y != 0:
    x, y = y, x % y
gcd = x

print("GCD:", gcd)

if gcd == 0:
    print("LCM: 0")
else:
    print("LCM:", abs(a * b) // gcd)
