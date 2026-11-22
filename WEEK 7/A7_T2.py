print("Program starting.")
numberlist = []
user_input = input("Insert comma separated integers: ")
parts = user_input.strip().split(",")

sum_of_integers = 0

for i in range(len(parts)):
    numies = parts[i].strip()
    if numies.isdigit() or (len(numies) > 1 and (numies[0] == "-" or numies[0] == "+") and numies[1:].isdigit()):
        value = int(numies)
        numberlist.append(value)
        sum_of_integers += value
    else:
        print("Invalid value '" + numies + "' detected.")

if len(numberlist) == 0:
    print("No values to analyze.")
else:
    print("There are", len(numberlist), "integers in the list.")
    if sum_of_integers % 2 == 0:
        print("Sum of the integers is " + str(sum_of_integers) + " and it's even")
    else:
        print("Sum of the integers is " + str(sum_of_integers) + " and it's odd")

print("Program ending.")