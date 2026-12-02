#Write a program to find the sum of all divisors of 12.
sum=0
for i in range(1,13):
    if 12%i==0:
        sum=sum+1
print ("The sum of all divisors of 12 is:",sum)