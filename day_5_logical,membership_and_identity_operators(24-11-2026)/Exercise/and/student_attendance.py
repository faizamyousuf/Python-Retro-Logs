# Write a program to check whether a student's marks are greater than 40 AND attendance is greater than 75.
marks = int(input("Enter the student's marks: "))
attendance = int(input("Enter the student's attendance percentage: "))
is_eligible = marks > 40 and attendance > 75
print("Is the student eligible?", is_eligible)