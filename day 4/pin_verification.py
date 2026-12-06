pin_c = "2004"
pin = input("enter 4-digit pin: ").strip()
if len(pin) != 4 or not pin.isdigit():
    print("INVALID PIN Format")
elif pin == pin_c:
    print("Access Granted")
else:
    print("Incorrect PIN")
