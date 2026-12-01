a = int(input("enter: "))
hours = a // 3600
minutes = (a % 3600) // 60
seconds = (a % 3600) % 60
print(hours, minutes, seconds)