p = float(input("enter: "))
if p >= 10000:
    dis = 0.20
elif p >= 5000:
    dis = 0.10
elif p >= 2000:
    dis = 0.05
else:
    dis = 0.0

print("discount:", dis)
print(p - (p * dis))
