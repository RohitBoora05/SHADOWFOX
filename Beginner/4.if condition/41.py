weight = int(input("Enter your weight(in kg):"))

height = float(input("Enter your height(in meters):"))

BMI = weight / (height*height)
print(BMI)

if BMI>30:
    print("Obsity")

elif 29 > BMI > 25:
    print("overweight")

elif 25 > BMI > 18.5:
    print("Normal")

else:
    print("underweight")