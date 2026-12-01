n = int(input("a: "))
m = int(input("b: "))
n = n ^ m
m = n ^ m
n = n ^ m
print("a =", n, "b =", m)

