row = int(input("Enter a no. of row: "))
col = int(input("Enter a no. of column: "))
seat = 1
for i in range(row):
    for j in range(col):
        if seat < 10:
            print(seat, end="  ")
        else:
            print(seat, end=" ")
        seat += 1
    print()
