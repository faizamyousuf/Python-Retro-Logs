#Write a program to check whether a person is eligible to vote (age must be 18 or above AND citizenship must be Indian).
age = int(input("Enter your age: "))
citizenship = input("Enter your citizenship (Indian/Non-Indian): ")

is_eligible = age >= 18 and citizenship == "Indian"
print("Are you eligible to vote?", is_eligible)