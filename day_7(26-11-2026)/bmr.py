
weight=int(input("enter your weight in kg:"))
height=int(input("enter your height in cm:"))
age=int(input("enter your age:"))
gender=input("enter the gender(m|f):")


if gender=="m":bmr=(10*weight)+(6.25*height)-(5*age)+5
else:bmr=(10*weight)+(6.25*height)-(5*age)-161


print("your bmr is:",bmr)


tdee=bmr*1.375
print("your tdee is:",tdee)