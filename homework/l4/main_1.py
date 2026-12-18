weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))


BMI = weight / height**2
if BMI < 19:
    print("Underweight.")
elif BMI < 25:
    print("Normalweight.")
else:
    print("Overweight.")
