m = int(input("Enter table limit: "))
n = int(input("Enter number of tables: "))
for i in range(1, n + 1):
    print("Table:", i)
    for j in range(1, m + 1):
        print(i, "*", j, "=", i * j)
    print()
