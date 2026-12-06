n = input("enter a string: ")
c = 0
for i in n:
    if i in "aAeEiIoOuU":
        c += 1
print(c)
