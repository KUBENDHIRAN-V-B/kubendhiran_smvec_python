a = int(input("Enter a number: "))

if a == 0:
    print("0")
else:
    sign = "-" if a < 0 else ""
    num = abs(a)
    binary = ""
    while num != 0:
        binary = str(num % 2) + binary
        num //= 2
    print(sign + binary)
