n = input("enter: ")
for i in n:
    if i.isdigit() and int(i) % 5 == 0:
        continue
    print(i, end='')
print()
