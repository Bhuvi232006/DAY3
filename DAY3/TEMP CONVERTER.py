temp = float(input("Enter temperature: "))
unit = input("Is that in C or F? ").upper()

if unit == "C":
    f = (temp * 9 / 5) + 32
    print("Fahrenheit:", round(f, 2))
elif unit == "F":
    c = (temp - 32) * 5 / 9
    print("Celsius:", round(c, 2))
else:
    print("Enter C or F")