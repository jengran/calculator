print("Simple Calculator")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose an operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter 1, 2, 3, or 4: ")

if choice == "1":
    result = num1 + num2
    print("Answer:", result)
elif choice == "2":
    result = num1 - num2
    print("Answer:", result)
elif choice == "3":
    result = num1 * num2
    print("Answer:", result)
elif choice == "4":
    if num2 == 0:
        print("Error: can't divide by zero")
    else:
        result = num1 / num2
        print("Answer:", result)
else:
    print("That wasn't a valid choice.")
