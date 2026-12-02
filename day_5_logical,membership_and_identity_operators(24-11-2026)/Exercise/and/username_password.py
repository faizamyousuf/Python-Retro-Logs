 #Write a program to check whether a username is "admin" AND password is "1234".
username = input("Enter your username: ")
password = input("Enter your password: ")
is_valid = username == "admin" and password == "1234"
print("Is the username 'admin' and password '1234'?", is_valid) 