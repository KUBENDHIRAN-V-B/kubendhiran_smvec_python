username = input("enter the username: ")
password = input("enter the password: ")
if username == "Student":
    if password == "Student@123":
        print("login successful")
    else:
        print("password not matching")
else:
    print("username not matching")

