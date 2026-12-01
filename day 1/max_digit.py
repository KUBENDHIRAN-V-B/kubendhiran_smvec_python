a = abs(int(input("Enter a number: ")))
b = []

if a == 0:
    b.append(0)
else:
    while a != 0:
        b.append(a % 10)
        a //= 10

maxi = b[0]
for digit in b[1:]:
    if digit > maxi:
        maxi = digit

print("Digits:", b[::-1])
print("Max digit:", maxi)
