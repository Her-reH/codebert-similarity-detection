from math import tan, pi

def area_polygon(s, l):
    # Computes the area of a regular polygon
    # s: number of sides, l: length of each side
    area = s * (l ** 2) / (4 * tan(pi / s))  # Formula for polygon area
    return area  # Returns the calculated area
