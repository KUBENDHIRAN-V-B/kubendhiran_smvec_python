n = int(input("enter a number: "))
arr = []
for i in range(n, 0, -1):
    if n % i == 0:
        arr.append(i)
print(arr)

