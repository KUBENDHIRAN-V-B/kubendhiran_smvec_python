b=input()
a=0
d=0
s=0
sp=0
for i in b:
    if (i<='Z' and i>='A') or (i<='z' and i>='a'):
        a+=1
    elif (i<='9' and i>='0'):
        d+=1
    elif(i==" "):
        sp+=1
    else:
        s+=1
print(a,d,s,sp)
