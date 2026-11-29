from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg

print("Program starting.")

def option():
    options = input("Options:\n1 - Draw square\n2 - Draw circle\n3 - Save svg\n0 - Exit\nYour choice: ")
    return options

def choice(Dwg: Drawing):
    user_option = option()
    if user_option == "1":
        print("Insert square")
        left = int(input("- Left edge position: "))
        top = int(input("- Top edge position: "))
        side = int(input("- Side length: "))
        fill_color = input("- Fill color: ")
        stroke_color = input("- Stroke color: ")
        drawSquare(Dwg, left, top, side, fill_color, stroke_color)
        print()
        choice(Dwg)
    elif user_option == "2":
        print("Insert circle")
        center_x = int(input("- Center X coord: "))
        center_y = int(input("- Center Y coord: "))
        radius = int(input("- Radius: "))
        fill_color = input("- Fill color: ")
        stroke_color = input("- Stroke color: ")
        drawCircle(Dwg, center_x, center_y, radius, fill_color, stroke_color)
        print()
        choice(Dwg)
    elif user_option == "3":
        filename = input("Insert filename: ")
        print('Saving file to "', filename, '"', sep="")
        proceed = input("Proceed (y/n)?: ")
        if proceed.lower() == "y":
            saveSvg(Dwg, filename)
            print("Vector saved successfully!\n")
        else:
            print("Save cancelled.\n")
        choice(Dwg)
    elif user_option == "0":
        print("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown option!\n")
        choice(Dwg)

Dwg = Drawing()
choice(Dwg)