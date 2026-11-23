import math

def radians_to_degrees(radians: float) -> float:
    """
    Convert radians to degrees.

    Parameters:
    radians (float): The angle in radians.

    Returns:
    float: The angle in degrees.
    """
    # Formula: degrees = radians * (180 / π)
    degrees = radians * (180 / math.pi)
    return degrees

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        0,              # 0 radians
        math.pi / 2,    # 90 degrees
        math.pi,        # 180 degrees
        3 * math.pi / 2,# 270 degrees
        2 * math.pi,    # 360 degrees
        -math.pi / 4,   # -45 degrees
        1.5             # Arbitrary value
    ]

    for rad in test_cases:
        deg = radians_to_degrees(rad)
        print(f"{rad:.2f} radians = {deg:.2f} degrees")
