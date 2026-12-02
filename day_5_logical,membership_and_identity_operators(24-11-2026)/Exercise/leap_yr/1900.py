# Write a Python program to check whether the year 1900 is a century year or not.
year = 1900
is_century = (year % 100 == 0)and (year % 400 == 0)
print("Year", year, "is a century year." )