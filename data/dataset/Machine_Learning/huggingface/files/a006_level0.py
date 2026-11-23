def max_cuboid_volume(S: int) -> float:
    """
    Calculate the maximum volume of a cuboid given the sum of its sides.

    Parameters:
    S (int): The sum of the sides of the cuboid (l + w + h).

    Returns:
    float: The maximum volume of the cuboid.
    """
    # Handle edge cases where S is less than 3
    if S < 3:
        return 0  # Cannot form a cuboid with less than 3 units

    # Calculate the base value for each dimension
    base = S // 3
    remainder = S % 3

    # Distribute the remainder to maximize the product
    if remainder == 0:
        # All dimensions are equal
        return base ** 3
    elif remainder == 1:
        # Add 1 to one dimension
        return base * base * (base + 1)
    else:
        # Add 1 to two dimensions
        return base * (base + 1) * (base + 1)

# Test cases
if __name__ == "__main__":
    test_cases = [
        9,  # S = 9, l = w = h = 3, V = 27
        10, # S = 10, l = 3, w = 3, h = 4, V = 36
        2,  # S = 2, cannot form a cuboid, V = 0
        12, # S = 12, l = w = h = 4, V = 64
        7   # S = 7, l = 2, w = 2, h = 3, V = 12
    ]

    for S in test_cases:
        volume = max_cuboid_volume(S)
        print(f"Sum of sides: {S}, Maximum volume: {volume}")
