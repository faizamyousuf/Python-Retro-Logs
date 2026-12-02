#Write a function check_value(val) that prints "No value given" if val is None, and otherwise prints the value.
value = int(input("Enter a value: "))
value = None
print((value is None and "No value given") or value)