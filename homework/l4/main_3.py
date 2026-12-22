num_1 = float(input("Enter the first number: "))
num_2 = float(input("Enter the second number: "))
num_3 = float(input("Enter the third number: "))

if num_1 == num_2 or num_1 == num_3 or num_2 == num_3:
    print("There are equal numbers. Please enter different numbers.")
else:
    max = num_1
    if num_2 > max:
        max = num_2
    if num_3 > max:
        max = num_3

    print("The maximum number is:", max)
