# Write a program to check whether a student is eligible for a scholarship if marks are above 90 OR family income is below 20000.

marks = int(input("Enter your marks: "))
income = int(input("Enter your family income: "))
is_eligible = marks > 90 or income < 20000
print(is_eligible)