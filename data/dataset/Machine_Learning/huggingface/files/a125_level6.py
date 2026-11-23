def is_triangle_valid(side1, side2, side3):
    """
    Check if the given angles form a valid triangle.
    :param side1: First angle
    :param side2: Second angle
    :param side3: Third angle
    :return: True if the angles form a triangle, False otherwise
    """
    angles = [side1, side2, side3]
    return sum(angles) == 180
