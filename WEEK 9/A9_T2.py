############################################################
# Task A9_T2
# Kasra Zahedi
# Date: 2026 - 12 - 4
############################################################
import sys
print ("Program starting.")
GREEN = "\033[92m"
RESET = "\033[0m"
while True:
    try:
        inputer = int(input(RESET + "Insert exit code (0 - 255): " + GREEN))
        break
    except ValueError:
         print(RESET + "Error code (enter integer)")
if inputer == 0:
    print(RESET + "clean exit")
else:
    print(RESET + "Error code")
sys.exit(inputer)