# Now lets do a calculator for temperature
temp_type = input("What temperature type are you looking for? ").upper()
match temp_type:
    case "C":
        org_temp = input("Which temperature are you converting from ").upper()
        match org_temp:
            case "F": # Fahrenheit = (Celsius * 9/5) +32 -> Fahrenheit - 32 = Celsius * 9/5 -> (Fahrenheit - 32) / 9/5 = C
                fahrenheit = float(input("What is the temperature in Fahrenheit? "))
                celsius1 = (fahrenheit - 32)
                celsius = celsius1 * (5/9)
                print(f"The temperature in celsius is {celsius}")
            case "K": # Kelvin = Celsius + 273.15
                kelvin = float(input("What is the temperature in Kelvin? "))
                celsius = kelvin - 273.15
                print(f"The temperature in celsius is {celsius}")
    case "F":
        org_temp = input("Which temperature are you converting from ").upper()
        match org_temp:
            case "C":
                celsius = float(input("What is the temperature in Celsius? "))
                fahrenheit = (celsius * 9/5) + 32
                print(f"The temperature in fahrenheit is {fahrenheit}")
            case "K":
                kelvin = float(input("What is the temperature in Kelvin? "))
                celsius = kelvin - 273.15
                fahrenheit = (celsius * 9/5) + 32
                print(f"The temperature in fahrenheit is {fahrenheit}")
    case "K":
        org_temp = input("Which temperature are you converting from ").upper()
        match org_temp:
            case "C":
                celsius = float(input("What is the temperature in Celsius? "))
                kelvin = celsius + 273.15
                print(f"The temperature in kelvin is {kelvin}")
            case "F":
                fahrenheit = float(input("What is the temperature in Fahrenheit? "))
                celsius = (fahrenheit - 32) * 9/5
                kelvin = celsius + 273.15
                print(f"The temperature in Kelvin is {kelvin}")
    case _:
        print("Invalid input")
