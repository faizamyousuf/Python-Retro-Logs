#Write a program to check whether a number is positive, even, AND less than 100.
num=int(input("Enter a number: "))
is_positive_even_less100 = num > 0 and num % 2 == 0 and num < 100
print(is_positive_even_less100)