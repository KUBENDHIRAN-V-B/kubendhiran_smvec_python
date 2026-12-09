n = int(input("Enter No. of Students: "))
m = int(input("Enter No. of Subjects: "))
for i in range(1, n + 1):
    total = 0
    print(f"Student {i}")
    for j in range(1, m + 1):
        total += int(input(f"Subject {j} mark: "))
    avg = total / m if m > 0 else 0
    print("Total Mark:", total)
    print("Average:", avg)
