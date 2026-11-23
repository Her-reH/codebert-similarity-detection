from math import sin, pi

def calculate_polygon_area(num_sides, side_length):
    """
    Calculate the area of a regular polygon using a different formula.
    :param num_sides: Number of sides in the polygon
    :param side_length: Length of each side
    :return: Area of the polygon
    """
    if num_sides < 3:
        raise ValueError("A polygon must have at least 3 sides.")
    return (num_sides * side_length ** 2) / (4 * sin(pi / num_sides))
