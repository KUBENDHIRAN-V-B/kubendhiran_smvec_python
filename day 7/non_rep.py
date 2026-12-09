s=input()
found=False
for i in s:
    if s.count(i)==1:
        print(i)
        found=True
        break
if not found:
    print("no unique character in the string")