#Write a program to check whether a person's age is between 18 and 30 (including both).
age = int(input("Enter your age: "))
is_age_valid = age >= 18 and age <= 30
print("Is the person's age between 18 and 30?", is_age_valid)