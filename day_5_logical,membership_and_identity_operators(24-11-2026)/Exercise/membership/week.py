# Write a program to check whether "Sunday" is NOT present in the list ["Monday", "Tuesday", "Saturday"].
week_list = ["Monday", "Tuesday", "Saturday"]
day = "Sunday"
is_not_present = day not in week_list
print("The day", day, "is NOT present in the list:", is_not_present)