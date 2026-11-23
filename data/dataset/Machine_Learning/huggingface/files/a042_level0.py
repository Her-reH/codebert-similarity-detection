def find_slope(point1: tuple, point2: tuple) -> float | None:
    """
    Calculate the slope of a line given two points (x1, y1) and (x2, y2).

    Parameters:
    point1 (tuple): The first point as a tuple (x1, y1).
    point2 (tuple): The second point as a tuple (x2, y2).

    Returns:
    float | None: The slope of the line, or None if the line is vertical (undefined slope).
    """
    # Unpack the points into coordinates
    x1, y1 = point1
    x2, y2 = point2

    # Handle edge case: vertical line (undefined slope)
    if x1 == x2:
        return None

    # Calculate the slope using the formula: (y2 - y1) / (x2 - x1)
    slope = (y2 - y1) / (x2 - x1)
    return slope

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((1, 2), (3, 4)),  # Normal case
        ((0, 0), (1, 1)),  # Line with slope 1
        ((2, 3), (2, 5)),  # Vertical line (undefined slope)
        ((4, 4), (4, 4)),  # Same point (undefined slope)
        ((-1, -1), (1, 1)) # Negative to positive slope
    ]

    for point1, point2 in test_cases:
        slope = find_slope(point1, point2)
        print(f"Points: {point1}, {point2}")
        print(f"Slope: {slope}")
        print("---")
