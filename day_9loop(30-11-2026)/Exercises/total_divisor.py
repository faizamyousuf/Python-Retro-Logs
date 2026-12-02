# Write a program to count the total number of divisors of 24.
count=0
for i in range (1,25):
    if 24%i==0:
        count=count+1
print("The total number of divisors of 24 is:",count)