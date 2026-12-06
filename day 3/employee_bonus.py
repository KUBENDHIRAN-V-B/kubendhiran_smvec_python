exp = int(input("Enter the years of experience: "))
salary = 50000

if exp >= 10:
    bonus_rate = 0.20
elif exp >= 6:
    bonus_rate = 0.15
elif exp >= 3:
    bonus_rate = 0.10
else:
    bonus_rate = 0.05

final_salary = salary + (salary * bonus_rate)
print(f"The employee bonus is: {int(bonus_rate * 100)}%")
print("Final salary:", final_salary)
