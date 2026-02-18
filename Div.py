##Lets do now a division
num1 = (float(input("Enter the first number: ")))
num2 = (float(input("Enter the second number: ")))
print(f"{num1} divided by {num2}")
if num2 == 0:
    print("Error: Division by zero is not allowed")
else:
    div_result = num1 / num2
    print(f"The division between {num1} and {num2} is {div_result}")
