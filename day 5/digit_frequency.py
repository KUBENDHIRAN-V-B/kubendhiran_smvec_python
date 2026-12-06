n = input("enter: ")
tar = input("enter target digit: ").strip()
c = 0
for i in n:
    if i == tar:
        c += 1
print(c)
