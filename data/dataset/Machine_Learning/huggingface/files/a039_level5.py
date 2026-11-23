from math import tan, pi

def polygon_area(sides, length):
    if sides < 3:
        return "Invalid number of sides (must be 3 or more)"
    else:
        return (sides * (length ** 2)) / (4 * tan(pi / sides))
