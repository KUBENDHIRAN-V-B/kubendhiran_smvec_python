n = int(input("enter: "))
org = abs(n)
s = 0
temp = org
while temp != 0:
    r = temp % 10
    s += r
    temp //= 10
if s != 0 and org % s == 0:
    print("harshad number")
else:
    print("not harshad number")

