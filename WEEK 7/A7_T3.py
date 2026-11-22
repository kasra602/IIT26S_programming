WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday")
def readFile(filename, rows):
    print('Reading file "' + filename + '".')
    rows.clear()
    filehandle = open(filename, "r", encoding="utf-8")
    Skipper = filehandle.readline()
    while True:
        line = filehandle.readline()
        if len(line) == 0:
            break
        if line != "\n":
            rows.append(line.strip())
    filehandle.close()
    return None
def analyseTimestamps(rows, results):
    print("Analysing timestamps.")
    results.clear()
    day_counts = [0, 0, 0, 0, 0, 0, 0]
    for i in range(len(rows)):
        current_row = rows[i]
        for j in range(len(WEEKDAYS)):
            if current_row.startswith(WEEKDAYS[j]):
                day_counts[j] += 1
    results.append("### Timestamp analysis ###")
    for i in range(len(WEEKDAYS)):
        results.append("- " + WEEKDAYS[i] + " " + str(day_counts[i]) + " stamps")
    results.append("### Timestamp analysis ###")
    day_counts.clear()
    return None
def displayResults(results):
    print("Displaying results.")
    for i in range(len(results)):
        print(results[i])
    return None
def main():
    print("Program starting.")
    rows = []
    results = []
    filename = input("Insert filename: ")
    readFile(filename, rows)
    analyseTimestamps(rows, results)
    displayResults(results)
    rows.clear()
    results.clear()
    print("Program ending.")
    return None
main()