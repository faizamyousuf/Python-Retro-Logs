#Write a program to display all divisors of 25 and count them.
num=25
count=0
for i in range(1,26):
    if num%i==0:
        print(i)
        count=count+1
print("The total number of divisors of 25 is:",count)