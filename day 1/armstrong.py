a = int(input("enter: "))
org = a

if a < 0:
    print("It is not an ARMSTRONG")
else:
    n = len(str(a))
    total = 0
    while a != 0:
        b = a % 10
        total += b ** n
        a //= 10

    print(total)

    if org == total:
        print("It is an ARMSTRONG")
    else:
        print("It is not an ARMSTRONG")
