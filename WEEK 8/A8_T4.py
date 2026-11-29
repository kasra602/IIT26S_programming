from datetime import datetime

MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

print("Program starting.")

def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    PTimestamps.clear()
    filehandle = open(PFilename, "r", encoding="utf-8")
    while True:
        line = filehandle.readline()
        if len(line) == 0:
            break
        clean_line = line.strip()
        if len(clean_line) > 0:
            stamp = datetime.strptime(clean_line, "%Y-%m-%dT%H:%M")
            PTimestamps.append(stamp)
    filehandle.close()
    return None

def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    count = 0
    for i in range(len(PTimestamps)):
        if PTimestamps[i].year == PYear:
            count += 1
    return count

def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    count = 0
    for i in range(len(PTimestamps)):
        month_index = PTimestamps[i].month - 1
        if MONTHS[month_index] == PMonth:
            count += 1
    return count

def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    count = 0
    for i in range(len(PTimestamps)):
        weekday_index = PTimestamps[i].weekday()
        if WEEKDAYS[weekday_index] == PWeekday:
            count += 1
    return count

def option():
    options = input("Options:\n1 - Calculate amount of timestamps during year\n2 - Calculate amount of timestamps during month\n3 - Calculate amount of timestamps during weekday\n0 - Exit\nYour main: ")
    return options

def main(timestamps: list[datetime]):
    user_option = option()
    if user_option == "1":
        year_input = int(input("Insert year: "))
        amount = calculateYears(year_input, timestamps)
        print("Amount of timestamps during year '", year_input, "' is ", amount, "\n", sep="")
        main(timestamps)
    elif user_option == "2":
        month_input = input("Insert month: ")
        amount = calculateMonths(month_input, timestamps)
        print("Amount of timestamps during month '", month_input, "' is ", amount, "\n", sep="")
        main(timestamps)
    elif user_option == "3":
        weekday_input = input("Insert weekday: ")
        amount = calculateWeekdays(weekday_input, timestamps)
        print("Amount of timestamps during weekday '", weekday_input, "' is ", amount, "\n", sep="")
        main(timestamps)
    elif user_option == "0":
        print("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown option!\n")
        main(timestamps)

timestamps: list[datetime] = []
filename = input("Insert filename: ")
readTimestamps(filename, timestamps)
main(timestamps)