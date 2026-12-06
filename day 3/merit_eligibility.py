m = int(input("enter: "))
s = int(input("enter: "))
avg = (m + s) // 2
print(avg)
print(("not available", "available")[m >= 80 and s >= 80 and avg >= 85])
