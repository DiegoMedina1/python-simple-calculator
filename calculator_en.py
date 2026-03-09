print("Simple Calculator")

num1 = float(input("Insert the first number: "))
num2 = float(input("Insert the second number: "))

print("Operators available:")
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

op = input("Choose one operation (1/2/3/4): ")

if op == "1":
    result = num1 + num2
    print("Result is:", result)

elif op == "2":
    result = num1 - num2
    print("Result is:", result)

elif op == "3":
    result = num1 * num2
    print("Result is:", result)

elif op == "4":
    if num2 != 0:
        result = num1 / num2
        print("Result is:", result)
    else:
        print("You cannot divide by 0")

else:
    print("Invalid operation")