n = int(input().strip()[::-1])
while n != 0:
    if n % 10 != 0:
        print(n % 10, end='')
    n //= 10
print()

