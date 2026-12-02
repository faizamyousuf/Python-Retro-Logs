weight=int(input("enter the weight in kg:"))
height=int(input("enter the height in cm:"))

mtr=height/100
bmi=weight/mtr**2
if bmi<19:print("underweight")
elif bmi<25:print("normal")
elif bmi<30:print("overweight")
else:print("obese")