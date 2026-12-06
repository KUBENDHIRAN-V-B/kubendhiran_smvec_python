n = int(input("enter: "))
if n <= 0:
    print("Invalid input")
else:
    p = 0
    m = 0
    i = 2
    while m < n:
        is_prime = True
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            p = i
            m += 1
        i += 1
    print(p)
