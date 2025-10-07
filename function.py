def calculator(num1, num2):

    operator = input("pick an operator from the list (+, *, -, /): ")
    
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "cannot divide by zero"
        return num1 / num2
    else:
        return "Invalid operator, please choose only from the available operator."

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

result = calculator(num1, num2)
print(result)    