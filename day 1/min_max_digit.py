a = abs(int(input("Enter a number: ")))

if a == 0:
    l, s = 0, 0
else:
    l = 0
    s = 9
    while a != 0:
        d = a % 10
        if d > l:
            l = d
        if d < s:
            s = d
        a //= 10

print(l, s)
