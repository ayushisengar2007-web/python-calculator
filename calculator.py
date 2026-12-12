

import math

import math

while True:
    print("\n===== PYTHON SCIENTIFIC CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Floor Division (//)")
    print("8. Square")
    print("9. Square Root")
    print("10. Percentage")
    print("11. Exit")
    choice = input("\nChoose an operation (1-11): ")

    if choice == "11":
        print("Thank you for using the calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5",
                      "6", "7", "8", "9", "10"]:
        print("Invalid choice! Please try again.")
        continue

    if choice in ["8", "9"]:
        num = float(input("Enter a number: "))

        if choice == "8":
            print("Square:", num ** 2)

        elif choice == "9":
            if num < 0:
                print("Error! Square root of a negative number is not supported here.")
            else:
                print("Square Root:", math.sqrt(num))

    elif choice == "10":
        num = float(input("Enter the number: "))
        percentage = float(input("Enter percentage: "))

        print("Result:", (num * percentage) / 100)

    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", num1 + num2)

        elif choice == "2":
            print("Result:", num1 - num2)

        elif choice == "3":
            print("Result:", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Result:", num1 / num2)

        elif choice == "5":
            if num2 == 0:
                print("Error! Cannot calculate modulus by zero.")
            else:
                print("Result:", num1 % num2)

        elif choice == "6":
            print("Result:", num1 ** num2)

        elif choice == "7":
            if num2 == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Result:", num1 // num2)

    print("Calculation completed!")
