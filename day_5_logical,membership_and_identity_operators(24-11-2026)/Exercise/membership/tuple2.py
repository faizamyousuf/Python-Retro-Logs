#Write a program to check whether the number 100 is NOT present in the tuple (10, 20, 30, 40).
number_tuple = (10, 20, 30, 40)
number=int(input("Enter a number to check if it is NOT present in the tuple: "))
is_not_present = number not in number_tuple
print("The number", number, "is NOT present in the tuple:", is_not_present)
