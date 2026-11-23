def is_equilateral_triangle(side1: float, side2: float, side3: float) -> bool:
    """
    Check if a triangle is equilateral.

    An equilateral triangle has all three sides of equal length.

    Parameters:
    side1 (float): Length of the first side.
    side2 (float): Length of the second side.
    side3 (float): Length of the third side.

    Returns:
    bool: True if the triangle is equilateral, False otherwise.
    """
    # Check if all sides are equal
    if side1 == side2 == side3:
        # Check if all sides are greater than 0 (valid triangle)
        if side1 > 0 and side2 > 0 and side3 > 0:
            return True
    return False


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 3, 3),  # Equilateral triangle
        (3, 3, 4),  # Not equilateral
        (0, 0, 0),  # Invalid triangle (all sides zero)
        (-1, -1, -1),  # Invalid triangle (negative sides)
        (5, 5, 5),  # Equilateral triangle
        (2, 3, 2),  # Not equilateral
    ]

    for sides in test_cases:
        result = is_equilateral_triangle(*sides)
        print(f"Sides: {sides} -> Equilateral: {result}")
