n = int(input("enter: "))
lar = int(input("enter: "))
second = None
for i in range(n - 1):
    num = int(input("enter: "))
    if num > lar:
        second = lar
        lar = num
    elif num < lar and (second is None or num > second):
        second = num

if second is None:
    print("No second largest distinct number")
else:
    print(second)
