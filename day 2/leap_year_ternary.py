'''
a=int(input("enter the value: "))
b=int(input("enter the value: "))
print((b,a)[a>=b])
'''
'''
n=int(input("enter a number"))
print(("no","yes")[n%5==0])
'''
'''
n=int(input("Enter:"))
print(("not two digit no.","Two digit no.")[n>=10 and n<=99])
'''

n = int(input("Enter a year: "))
is_leap = (n % 4 == 0 and n % 100 != 0) or (n % 400 == 0)
print(("not leap year", "leap year")[is_leap])