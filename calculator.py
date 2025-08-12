"""
   Create a simple Python program that asks the user to input two numbers and a mathematical operation (addition, subtraction, multiplication, or division).
   Perform the operation based on the user's input and print the result.
   Example: If a user inputs 10, 5, and +, your program should display 10 + 5 = 15.
"""
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
while True:
    print("Simple Calculator '\n")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.Divide")

    option = input("Chose an operation: ")
    if option == "1":
        result = num1 + num2
        print(f"The sum is {result}")
    else:
        print("Not a valid choice.")
