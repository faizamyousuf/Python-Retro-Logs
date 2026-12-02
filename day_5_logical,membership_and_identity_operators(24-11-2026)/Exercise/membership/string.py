#Write a program to check whether the letter "P" is present in the word "Python"
character=input("Enter a character to check if it is present in the word 'Python': ")
is_present = character in "Python"
print("The character", character, "is present in the word 'Python':", is_present)   