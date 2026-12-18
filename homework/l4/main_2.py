num_1 = float(input("Enter the first number: "))
num_2 = float(input("Enter the second number: "))

operation = input("Enter the operation (+, -, *, /): ")

res = None

if operation == "+":
    res = num_1 + num_2
elif operation == "-":
    res = num_1 - num_2
elif operation == "*":
    res = num_1 * num_2
elif operation == "/":
    res = num_1 / num_2

print(res)
