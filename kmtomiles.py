# Lets convert km to miles using coding
kilometers = float(input("Enter your distance in kilometers: "))
# Lets remember that 1km = 0.621371 miles
convertion_factor = 0.621371

miles = kilometers * convertion_factor

print(f"{kilometers} kilometers is equal to {miles} miles")
