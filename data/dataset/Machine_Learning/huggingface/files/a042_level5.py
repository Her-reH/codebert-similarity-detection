def calculate_gradient(point_a, point_b):
    """
    Calculate the slope (gradient) between two points.
    :param point_a: Tuple (x1, y1) representing the first point
    :param point_b: Tuple (x2, y2) representing the second point
    :return: The slope between the two points
    """
    x1, y1 = point_a
    x2, y2 = point_b
    if x1 == x2:
        raise ValueError("Division by zero: x-coordinates cannot be the same.")
    return (y2 - y1) / (x2 - x1)
