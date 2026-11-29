import math
print("Program starting.")
def option():
    options = input("\nOptions:\n1 - Add\n2 - Subtract\n3 - Multiply\n4 - Divide\n0 - Exit\nYour choice: ")
    return options

def add(P1: float, P2: float):
    return P1 + P2

def subtract(P1: float, P2: float):
    return P1 - P2

def Multiply(P1: float, P2: float):
    return P1 * P2

def divide(P1: float, P2: float):
    return P1 / P2

def choice():
    user_option = option()
    if user_option == "1":
        P1 = float(input("Insert first addend value: "))
        P2 = float(input("Insert Second addend value: "))
        sumP = add(P1,P2)
        print(P1, "+", P2, "=", sumP)
        choice()
    elif user_option == "2":
        P1 = float(input("Insert first addend value: "))
        P2 = float(input("Insert Second addend value: "))
        sumP = subtract(P1,P2)
        print(P1, "-", P2, "=", sumP)
        choice()
    elif user_option == "3":
        P1 = float(input("Insert first addend value: "))
        P2 = float(input("Insert Second addend value: "))
        sumP = Multiply(P1,P2)
        print(P1, "*", P2, "=", sumP)
        choice()
    elif user_option == "4":
        P1 = float(input("Insert first addend value: "))
        P2 = float(input("Insert Second addend value: "))
        sumP = divide(P1,P2)
        print(P1, "/", P2, "=", sumP)
        choice()
    elif user_option == "0":
        print ("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown input. Try again.")
        choice()

choice()