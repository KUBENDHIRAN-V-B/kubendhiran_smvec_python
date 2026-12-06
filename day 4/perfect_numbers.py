for i in range(1, 50):
    total = 0
    for j in range(1, i):
        if i % j == 0:
            total += j
    if total == i:
        print("perfect", i)
    else:
        print("not perfect", i)
