from math import tan, pi

def polygon_area(sides, length):
    area = sides * (length ** 2) / (4 * tan(pi / sides))
    return area
