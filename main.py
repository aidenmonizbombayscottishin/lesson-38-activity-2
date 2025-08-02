height = float(input("Enter you height in cm: "))
weight = float(inout("Enter your weight in kg"))

BMI = weight / (height/100)**2

print("Your Bmi is", BMI)

if BMI <= 18.4:
    print("You are underwight.")
elif BMI <= 24.9:
    print("you are healthy.")
elif BMI <= 24.9:
    print("you are obese.")
elif BMI <= 24.9:
    print("you are fat.")
elif BMI <= 24.9:
    print("you are severly fat.")