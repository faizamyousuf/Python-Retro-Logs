#Create a list a, assign b = a, and then create c = a.copy(). Print the results of a is b and a is c.
a=[1,2,3,4,5]
b=a
c=a.copy()
print(a is b)
print(a is c)