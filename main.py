num1 = float(input("Please enter the first number: "))
num2 = float(input("Please enter the second number: "))
op = input("Choose an operation (+, -, *, /): ")

if op == "+":
    print("Result: ", num1 + num2)
elif op == "-":
    print("Result: ", num1 - num2)
elif op == "*":
    print("Result: ", num1 * num2)
elif op == "/":
    print("Result: ", num1 / num2)
else:
    print("Invalid input")  