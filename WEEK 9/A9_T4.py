############################################################
# Task A9_T4
# Kasra Zahedi
# Date: 2026 - 12 - 5
############################################################
import sys
GREEN = "\033[92m"
RESET = "\033[0m"
TEMP_MIN = -273.15
TEMP_MAX = 10000
def collectCelsius():
    print("Program starting.")
    inputer = input(RESET + "Insert Celsius: " + GREEN)
    try:
        inputer2 = float(inputer)
    except ValueError:
        print(RESET + "could not convert string to float: '{}'".format(inputer))
        print("Program ending.")
        sys.exit(0)
    if inputer2 > TEMP_MAX:
        print(inputer2, RESET + "temprature out of range.")
    elif inputer2 < TEMP_MIN:
        print(inputer2, RESET + "temprature out of range.")
    else:
        print(RESET + "You inserted", inputer2, "°C")
    print("Program ending.")
collectCelsius()