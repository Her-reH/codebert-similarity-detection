import math

def calculate_polygon_area(num_sides: int, side_length: float) -> float:
    """
    Calculate the area of a regular polygon.

    Parameters:
    num_sides (int): Number of sides in the polygon.
    side_length (float): Length of each side.

    Returns:
    float: Area of the regular polygon.

    Raises:
    ValueError: If num_sides is less than 3 or side_length is non-positive.
    """
    # Validate input
    if num_sides < 3:
        raise ValueError("A polygon must have at least 3 sides.")
    if side_length <= 0:
        raise ValueError("Side length must be a positive number.")

    # Calculate the area using the formula for regular polygons:
    # Area = (n * s^2) / (4 * tan(π / n))
    # where n is the number of sides and s is the side length
    numerator = num_sides * (side_length ** 2)
    denominator = 4 * math.tan(math.pi / num_sides)
    area = numerator / denominator

    return area

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (3, 5),  # Triangle
        (4, 4),  # Square
        (5, 6),  # Pentagon
        (6, 3),  # Hexagon
        (2, 5),  # Invalid: less than 3 sides
        (4, -2), # Invalid: negative side length
    ]

    for sides, length in test_cases:
        try:
            area = calculate_polygon_area(sides, length)
            print(f"Polygon with {sides} sides and side length {length} has area: {area:.2f}")
        except ValueError as e:
            print(f"Error for {sides} sides and side length {length}: {e}")
