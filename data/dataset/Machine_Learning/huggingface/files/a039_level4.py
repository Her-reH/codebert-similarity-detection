from math import tan, pi

def area_polygon(s, l):
    # Calculate the denominator
    denominator = 4 * tan(pi / s)
    # Calculate the numerator
    numerator = s * (l ** 2)
    # Compute the area
    polygon_area = numerator / denominator
    return polygon_area
