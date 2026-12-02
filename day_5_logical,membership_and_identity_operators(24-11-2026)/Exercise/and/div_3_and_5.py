#Write a program to check whether a number is divisible by both 3 AND 5.
number = int(input("Enter a number: "))
is_divisible_by_3_and_5 = number % 3 == 0 and number % 5 == 0
print("Is the number divisible by both 3 and 5?", is_divisible_by_3_and_5)