fees = input("fees paid (yes/no): ").strip().lower()
if fees == "yes":
    hall_ticket = input("hallticket (yes/no): ").strip().lower()
    if hall_ticket == "yes":
        has_id = input("id (yes/no): ").strip().lower()
        if has_id == "yes":
            print("you can write exam")
        else:
            print("bring your id card")
    else:
        print("bring your hallticket")
else:
    print("pay your fees")
