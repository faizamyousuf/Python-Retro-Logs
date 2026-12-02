#Write a Python program to check whether the year 2100 is a leap year or not.
year = 2100
is_leap = (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))
print("Year", year, "is a leap year." )