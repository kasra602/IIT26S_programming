print("Program starting.")

def readFile(filename, numies):
    numies.clear()
    filehandle = open(filename, "r", encoding="utf-8")
    while True:
        line = filehandle.readline()
        if len(line) == 0:
            break
        clean_line = line.strip()
        if len(clean_line) > 0:
            numies.append(float(clean_line))
    filehandle.close()
    return None

def getsum(numies):
    total = 0.0
    for i in range(len(numies)):
        total += numies[i]
    return round(total, 1)

def getaverage(numies):
    if len(numies) == 0:
        return 0.0
    total = 0.0
    for i in range(len(numies)):
        total += numies[i]
    avg = total / len(numies)
    return round(avg, 1)

def option():
    options = input("\nOptions:\n1 - Read values\n2 - Amount of values\n3 - Calculate sum of values\n4 - Calculate average of values\n0 - Exit\nYour choice: ")
    return options

def choice(numies):
    user_option = option()
    if user_option == "1":
        filename = input("Insert filename: ")
        readFile(filename, numies)
        choice(numies)
    elif user_option == "2":
        print("Amount of values", len(numies))
        choice(numies)
    elif user_option == "3":
        sumP = getsum(numies)
        print("Sum of values", sumP)
        choice(numies)
    elif user_option == "4":
        avgP = getaverage(numies)
        print("Average of values", avgP)
        choice(numies)
    elif user_option == "0":
        print("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown option!")
        choice(numies)

numies = []
choice(numies)