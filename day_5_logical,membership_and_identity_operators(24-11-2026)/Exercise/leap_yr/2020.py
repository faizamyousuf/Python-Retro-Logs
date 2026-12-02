#Write a Python program to check whether the year 2020 is divisible by 4, but not divisible by 100.
year = 2020
is_divisible_by_4 = (year % 4 == 0) and (year % 100 != 0)
print("Year", year, "is divisible by 4 but not by 100.")
print(is_divisible_by_4 )