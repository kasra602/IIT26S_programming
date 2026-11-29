from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle

def drawSquare(P1: Drawing, left, top, sideLength, color, strokeColor):
    P1.add(Rect(insert=(left, top), size=(sideLength, sideLength), fill=color, stroke=strokeColor))
    return None

def drawCircle(P1: Drawing, centerX, centerY, radius, color, stroke):
    P1.add(Circle(center=(centerX, centerY), r=radius, fill=color, stroke=stroke))
    return None

def saveSvg(P1: Drawing, file):
    P1.saveas(file, pretty=True, indent=2)
    return None