number1=int(input("enter the first number:"))
number2=int(input("enter the second number:"))
number3=int(input("enter the third number:"))
if number1>number2 and number1>number3:
    print("the largestnumber is :",number1)

elif number2>number1 and number2>number3:
    print("the largest number is:",number2)
elif number3>number1 and number3>number2:
    print("the largest number is:",number3)
else:
    print("all numbers are equal")