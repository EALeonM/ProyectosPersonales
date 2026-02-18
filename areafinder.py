## Now lets find areas of shapes
from pkg_resources import non_empty_lines

shape = (input("Enter the shape of your shape: ")).lower()
area = 0

match shape:
    case 'rectangle':
        base = float(input("Enter the base of the rectangle: "))
        length = float(input("Enter the length of the rectangle: "))
        area = base * length
    case "square":
        side = float(input("Enter the base of the square: "))
        area = side ** 2
    case "triangle":
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        area = base * height / 2
    case "circle":
        radius = float(input("Enter the radius of the circle: "))
        area = 3.14159 * radius ** 2
    case _:
        print("Not a valid shape")
if area is not None:
    print(f"The area of {shape} is {area}")
