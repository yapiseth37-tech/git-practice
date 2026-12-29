for i in range(10):
    print(i)

def greet():
    return "Hello"
print(greet())

def calculator(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            return "Cannot be divisible by 0"
        return num1 / num2
    return "Invalid Operator!"