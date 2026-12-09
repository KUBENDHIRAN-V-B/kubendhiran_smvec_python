n = int(input("Enter no. of employees: "))
d = 3
for i in range(1, n + 1):
    total = 0
    print(f"\nEmployee {i}:")
    for j in range(1, d + 1):
        hours = int(input(f"Day {j} Working Hours: "))
        total += hours
    print("Total working hours:", total)
