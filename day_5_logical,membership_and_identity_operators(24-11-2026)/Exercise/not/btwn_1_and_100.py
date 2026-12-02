#Write a program to check whether a number is NOT between 1 and 100.
number=int(input("Enter a number: "))
is_not_between_1_and_100 = number < 1 or number > 100
print("The number is not between 1 and 100: is_not_between_1_and_100", is_not_between_1_and_100)