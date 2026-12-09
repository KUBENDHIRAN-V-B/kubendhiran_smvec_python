row = int(input("Enter the row: "))
col = int(input("Enter the col: "))
total_seats = row * col


def show_seats(booked_seats):
    seat = 1
    for i in range(row):
        for j in range(col):
            if seat not in booked_seats:
                print(seat, end="  " if seat < 10 else " ")
            else:
                print("  ", end=" ")
            seat += 1
        print()


show_seats([])
booked = []
while True:
    n = int(input("Enter a seat No. to book (0 to exit): "))
    if n == 0:
        print("Thank You!")
        break
    elif n < 1 or n > total_seats:
        print("Invalid seat number")
    elif n not in booked:
        booked.append(n)
        print("Booked")
    else:
        print("Unavailable, selected seat is already booked")
        print("\nAvailable seats")
        show_seats(booked)
