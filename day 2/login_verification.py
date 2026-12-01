print("Sign up page")
username = input("enter username: ")
password = input("enter password: ")
print("Login page")
user = input("enter username: ")
passw = input("enter password: ")
u_correct = username == user
p_correct = password == passw
login = u_correct and p_correct

print("username :", u_correct)
print("password :", p_correct)
print("login    :", login)
