sugar_level=int(input("blood sugar level"))
if sugar_level<100:
    print("normal")
elif sugar_level<125:
    print("prediabetes")
else:
    print("diabetes")