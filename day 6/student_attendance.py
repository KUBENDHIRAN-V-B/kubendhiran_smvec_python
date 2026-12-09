n = int(input("Enter no. of students: "))
m = int(input("Enter no. of days: "))
for i in range(1, n + 1):
    for j in range(1, m + 1):
        att = int(input(f"Enter attendance of student {i}, day {j}: "))
        print(f"Student {i} Day {j} - Attendance {att}", end=" | ")
    print()
