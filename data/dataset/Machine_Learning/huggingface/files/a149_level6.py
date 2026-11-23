def is_triangle_equilateral(a, b, c):
    """
    Check if a triangle is equilateral by comparing its sides.
    :param a: First side of the triangle
    :param b: Second side of the triangle
    :param c: Third side of the triangle
    :return: True if all sides are equal, False otherwise
    """
    return a == b and b == c
