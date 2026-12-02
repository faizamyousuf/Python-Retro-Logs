#Write a program to check whether a number is positive AND even
number = int(input("Enter a number: "))
is_positive_and_even = number > 0 and number % 2 == 0   
print("Is the number positive and even?", is_positive_and_even)