#Write a program to check whether a number is between 1 and 100 AND NOT equal to 50.
num = int(input("Enter a number: "))
is_between_1_and_100_and_not_50 = 1 <= num <= 100 and num != 50
print(is_between_1_and_100_and_not_50)