n = int(input("enter: "))
if n <= 1:
    print("No prime factors")
else:
    i = 2
    while n != 1:
        if n % i == 0:
            print(i, end=" ")
            n //= i
        else:
            i += 1
    print()
