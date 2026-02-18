# Now lets calculate km to miles and miles to km
distance_type = input("Type the distance type you wish to calculate: ").lower()

match distance_type:
    case "miles":
        convertion_factor = 0.621371
        kilometers = float(input("Enter distance in kilometers: "))
        miles = kilometers * convertion_factor
        print(f"{kilometers} kilometers is equal to {miles} miles")
    case "kilometers":
        convertion_factor = 0.621371
        miles = float(input("Enter distance in miles: "))
        kilometers = miles/convertion_factor
        print(f"{miles} miles is equal to {kilometers} kilometers")
    case _:
        print("Invalid input")

