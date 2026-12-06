############################################################
# Task A9_T1
# Kasra Zahedi
# Date: 2026 - 12 - 4
############################################################
print("Program starting.")
GREEN = "\033[92m"
RESET = "\033[0m"
def forest():
    total = 0
    while True:
        inputt = input(RESET + "\nInsert a floating-point value (0 to stop): " + GREEN)
        try:
            floater = float(inputt)
        except ValueError:
            print(RESET + "Error! '{}' couldn't be converted into float.".format(inputt))
            continue
        if floater == 0:
            print(RESET + "Final sum is {:.2f}".format(total))
            print("Program ending.")
            break
        else:
            total = total + floater
forest()


#raw = input("Insert a floating-point value (0 to stop): " + GREEN)
#print(RESET + "the number is: ", raw, end="")