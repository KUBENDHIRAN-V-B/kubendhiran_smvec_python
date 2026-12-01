num = abs(int(input("Enter: ")))

frequency = [0] * 10

if num == 0:
    frequency[0] = 1
else:
    while num != 0:
        digit = num % 10
        frequency[digit] += 1
        num //= 10

for digit, count in enumerate(frequency):
    if count > 0:
        print(f"Digit {digit}: {count}")
        

