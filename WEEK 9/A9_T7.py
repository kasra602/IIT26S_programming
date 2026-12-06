############################################################
# Task A9_T7
# Kasra Zahedi
# Date: 2026 - 12 - 6
############################################################
import sys
import os

def main():
    print("Program starting.")
    if len(sys.argv) != 3:
        print("Invalid amount of arguments.")
        print("[USAGE] python A9_T7.py src_file dst_file")
        print("Program ending.")
        return

    src_file = sys.argv[1]
    dst_file = sys.argv[2]
    print('Source file "' + src_file + '"')
    print('Destination file "' + dst_file + '"')

    if os.path.exists(dst_file):
        print('Destination file "' + dst_file + '" already exists.')
        answer = input("Do you want to overwrite it?(y/n): ").strip().lower()
        if answer != "y":
            print("Program ending.")
            return

    print('Copying file "' + src_file + '" to "' + dst_file + '".')
    try:
        source = open(src_file, "r", encoding="utf-8")
        content = source.read()
        source.close()

        destination = open(dst_file, "w", encoding="utf-8")
        destination.write(content)
        destination.close()
    except OSError:
        print('Couldn\'t copy "' + src_file + '" to "' + dst_file + '".')
        print("Exiting program.")
        sys.exit(1)

    print("Program ending.")

main()