weight = float(input("Input your weight: "))
unit = input("Killograms or Pounds (K/P): ")

if unit == "K":
    weight = weight *2.205
    unit = "lbs."
    print(f"Your weight is: {round(weight, 2)} {unit}")
elif unit == "P":
    weight = weight / 2.205
    unit = "kgs."
    print(f"Your weight is: {round(weight, 2)} {unit}")
else:
    print(f"{unit} was not recogonised")

