############################################################
# Task A9_T3
# Kasra Zahedi
# Date: 2026 - 12 - 5
############################################################
import sys
GREEN = "\033[92m"
RESET = "\033[0m"
def main():
    print("Program starting.")
    inputer = input(RESET + "Insert filename: " + GREEN)
    try:
        with open(inputer,"r") as file:
            inside = file.read()
    except OSError:
        print(RESET + "couldn't read file '{}'".format(inputer))
        sys.exit(1)

    print(RESET + "## {} ##".format(inputer))
    print(inside, end="")
    print("## {} ##".format(inputer))
    print ("Program ending.")
main()