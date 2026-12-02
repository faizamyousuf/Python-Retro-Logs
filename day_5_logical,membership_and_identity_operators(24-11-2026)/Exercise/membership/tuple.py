#Write a program to check whether the number 5 is present in the tuple (1, 3, 5, 7, 9)
number_tuple = (1, 3, 5, 7, 9)
number=int(input("Enter a number to check if it is present in the tuple: "))
is_present = number in number_tuple
print("The number", number, "is present in the tuple:", is_present)