num = int(input("Enter a number: "))


def fact(num):
    res = 1
    for i in range(1, num + 1):
        res *= i
    return res


print("The factorial of", num, "is:", fact(num))
