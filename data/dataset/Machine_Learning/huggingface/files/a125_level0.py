def is_valid_triangle(side1: float, side2: float, side3: float) -> bool:
    """
    Check if a triangle is valid based on the lengths of its sides.

    A triangle is valid if the sum of any two sides is greater than the third side.

    Parameters:
    side1 (float): Length of the first side.
    side2 (float): Length of the second side.
    side3 (float): Length of the third side.

    Returns:
    bool: True if the triangle is valid, False otherwise.
    """
    # Check if all sides are positive
    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        return False

    # Check the triangle inequality theorem
    return (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 4, 5),  # Valid triangle
        (1, 2, 3),  # Invalid triangle (1 + 2 == 3)
        (0, 1, 2),  # Invalid triangle (side <= 0)
        (-1, 2, 3), # Invalid triangle (side <= 0)
        (5, 5, 5),  # Valid triangle (equilateral)
        (2, 2, 5)   # Invalid triangle (2 + 2 < 5)
    ]

    for sides in test_cases:
        result = is_valid_triangle(*sides)
        print(f"Sides: {sides} -> Valid Triangle: {result}")
