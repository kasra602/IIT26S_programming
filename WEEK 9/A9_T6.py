############################################################
# Task A9_T6
# Kasra Zahedi
# Date: 2026 - 12 - 6
############################################################
GREEN = "\033[92m"
RESET = "\033[0m"
def write_lines_to_file(lines, filename):
    open_file = open(filename, "w")
    for i in lines:
        open_file.write(i + "\n")
    open_file.close()

def handle_interrupt(lines):
    if len(lines) == 0:
        print(RESET + "Closing suddenly.")
    else:
        print("Keyboard interrupt and unsaved progress!")
        answer = input(RESET + "Save before quit(y/n)?: " + GREEN).strip().lower()
        if answer == "y":
            filename = input(RESET + "Insert filename: " + GREEN)
            write_lines_to_file(lines, filename)

def main():
    print("Program starting.")
    lines = []
    while True:
        print(RESET + "Options:\n1 - Insert line\n2 - Save lines\n0 - Exit")
        try:
            choice = input(RESET + "Your choice: " + GREEN)
            if choice == "1":
                text = input(RESET + "Insert text: " + GREEN)
                lines.append(text)
            elif choice == "2":
                filename = input(RESET + "Insert filename: " + GREEN)
                write_lines_to_file(lines, filename)
                lines = []
            elif choice == "0":
                break
            else:
                print(RESET + "Unknown option!")
                continue
        except KeyboardInterrupt:
            handle_interrupt(lines)
            break

    print(RESET + "Program ending.")
main()