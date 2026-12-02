# Write a Python program to check whether the year 1800 is a century year and a leap year.
year = 1800
is_century = (year % 100 == 0)
is_leap = (year % 4 == 0 and year % 100 == 0) and (year % 100 != 0 and year % 400 == 0)
print("Year", year, "is a century year." )
print("Year", year, "is a leap year." )