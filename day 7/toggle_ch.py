ch=input()
'''for i in ch:
    if i.islower():
        print(i.upper(),end="")
    else:
        print(i.lower(),end="")
'''

result=""
for i in ch:
    if i<='Z' and i>='A':
        result+=chr(ord(i)+32)
    elif(i<='z' and i>='a'):
        result+=chr(ord(i)-32)

print(result)