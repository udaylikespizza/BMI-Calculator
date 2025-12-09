while True:
    height = int(input("Height in centi-meters\n"))
    weight = int(input("Weight in kilo-grams\n"))
    height = height / 100
    x = height ** 2
    BMI = weight / x
    print(BMI)
