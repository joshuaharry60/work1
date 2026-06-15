"""
weight = float(input("Enter your weight: "))
unit = (input("Kilogram or pounds? (K or L): "))
if unit == "K":
    weight = weight * 2.205
    unit = "Lbs"
    print(f"Your weight is: {round(weight, 2)} {unit}")

elif unit == "L":
    weight = weight / 2.205
    unit = "kgs."
    print(f"Your weight is: {weight} {unit}")

else:
    print(f"{unit} was not valid")
"""
     


weight = float(input("Enter your weight: "))
unit = input("kilogram or pound (K or L) ")
if unit == "K":
    weight = weight * 2.205
    unit = "lbs"
    print(f" Your weight is: {weight} {unit}")
elif unit == "L":
    weight == weight / 2.205
    unit = "kgs"
    print(f" Your weight is: {round(weight, 2)} {unit}")
else:
    print(f"{unit} was not valid")
    
