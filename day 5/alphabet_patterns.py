n = 6
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or j == 1 or i == n // 2 or j == n:
            if (i == 1 and j == 1) or (i == 1 and j == n):
                print(" ", end=" ")
                continue
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

print("\n\n")
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or j == 1 or i == n // 2 or j == n or i == n:
            if (i == 1 and j == n) or (i == n // 2 and j == n) or (i == n and j == n):
                print(" ", end=" ")
                continue
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

print("\n\n")
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or j == 1 or i == n or ((i == 2 or i == n - 1) and j == n):
            if (i == 1 and j == 1) or (i == n and j == 1) or ((i == 1 or i == n) and j == n):
                print(" ", end=" ")
                continue
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

