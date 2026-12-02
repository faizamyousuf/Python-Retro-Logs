#Write a program to display all divisors of a number entered by the user
num=int(input("enter a number:"))
for i in range (1,num+1):
    if num%i==0:
        print(i)