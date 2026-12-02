# Write a program to check whether a number is greater than 10 AND less than 50.
number=int(input("Enter a number: "))
is_number_valid = number > 10 and number < 50
print("Is the number greater than 10 and less than 50?", is_number_valid)