import math
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon

print("Program starting.")

def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    left = int(input("- Left edge position: "))
    top = int(input("- Top edge position: "))
    side = int(input("- Side length: "))
    fill_color = input("- Fill color: ")
    stroke_color = input("- Stroke color: ")
    PDwg.add(Rect(insert=(left, top), size=(side, side), fill=fill_color, stroke=stroke_color))
    print()
    return None

def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    center_x = int(input("- Center X coord: "))
    center_y = int(input("- Center Y coord: "))
    radius = int(input("- Radius: "))
    fill_color = input("- Fill color: ")
    stroke_color = input("- Stroke color: ")
    PDwg.add(Circle(center=(center_x, center_y), r=radius, fill=fill_color, stroke=stroke_color))
    print()
    return None

def drawHexagon(PDwg: Drawing) -> None:
    print("Insert hexagon details:")
    center_x = int(input("Middle point X: "))
    center_y = int(input("Middle point Y: "))
    apothem = int(input("Apothem length: "))
    fill_color = input("Insert fill: ")
    stroke_color = input("Insert stroke: ")

    circumradius = apothem / math.cos(math.radians(30))
    angles = (-60, 0, 60, 120, 180, 240)
    points = []

    for i in range(len(angles)):
        rad = math.radians(angles[i])
        px = round(center_x + circumradius * math.cos(rad))
        py = round(center_y + circumradius * math.sin(rad))
        points.append((px, py))

    PDwg.add(Polygon(points=points, fill=fill_color, stroke=stroke_color))
    print()
    return None

def saveSvg(PDwg: Drawing) -> None:
    filename = input("Insert filename: ")
    print('Saving file to "', filename, '"', sep="")
    proceed = input("Proceed (y/n)?: ")
    if proceed.lower() == "y":
        PDwg.saveas(filename, pretty=True, indent=2)
        print("Vector saved successfully!\n")
    else:
        print("Save cancelled.\n")
    return None

def option():
    options = input("Options:\n1 - Draw square\n2 - Draw circle\n3 - Draw hexagon\n4 - Save svg\n0 - Exit\nYour whatever: ")
    return options

def whatever(Dwg: Drawing):
    user_option = option()
    if user_option == "1":
        drawSquare(Dwg)
        whatever(Dwg)
    elif user_option == "2":
        drawCircle(Dwg)
        whatever(Dwg)
    elif user_option == "3":
        drawHexagon(Dwg)
        whatever(Dwg)
    elif user_option == "4":
        saveSvg(Dwg)
        whatever(Dwg)
    elif user_option == "0":
        print("Exiting program.\n\nProgram ending.")
    else:
        print("Unknown option!\n")
        whatever(Dwg)

Dwg = Drawing()
whatever(Dwg)