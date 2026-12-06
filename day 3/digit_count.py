n = abs(int(input("enter the number: ")))
c = 0
if n == 0:
    c = 1
else:
    while n != 0:
        c += 1
        n //= 10
print(c)
