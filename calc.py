##Lets do a complete calculator now
num1 = float(input("Enter the first number: "))
operator = input("Enter the operator: ")
num2 = float(input("Enter the second number: "))
if operator == "+":
    sum_result = num1 + num2
    print(f"The sum of {num1} and {num2} is {sum_result}")
elif operator == "-":
    rest_result = num1 - num2
    print(f"The difference of {num1} and {num2} is {rest_result}")
elif operator == "*":
    multiplication_result = num1 * num2
    print(f"The multiplication of {num1} and {num2} is {multiplication_result}")
elif operator == "/":
    division_result = num1 / num2
    print(f"The division of {num1} and {num2} is {division_result}")
elif operator == "**":
    power_result = num1 ** num2
    print(f"The power of {num1} and {num2} is {power_result}")
else:
    print("Invalid operator")
