def hamming_distance(x: int, y: int) -> int:
    """
    Calculate the Hamming distance between two integers.

    Parameters:
    x (int): The first integer.
    y (int): The second integer.

    Returns:
    int: The Hamming distance between x and y.
    """
    # Handle edge case: negative numbers
    if x < 0 or y < 0:
        raise ValueError("Inputs must be non-negative integers.")

    # Convert integers to binary strings and remove the '0b' prefix
    bin_x = bin(x)[2:]
    bin_y = bin(y)[2:]

    # Pad the shorter binary string with leading zeros
    max_len = max(len(bin_x), len(bin_y))
    bin_x = bin_x.zfill(max_len)
    bin_y = bin_y.zfill(max_len)

    # Count the number of differing bits
    distance = 0
    for bit_x, bit_y in zip(bin_x, bin_y):
        if bit_x != bit_y:
            distance += 1

    return distance

# Example usage
if __name__ == "__main__":
    test_cases = [
        (1, 4),  # Expected: 2
        (3, 1),  # Expected: 1
        (0, 0),  # Expected: 0
        (15, 15),  # Expected: 0
        (255, 0),  # Expected: 8
    ]

    for x, y in test_cases:
        result = hamming_distance(x, y)
        print(f"Hamming distance between {x} and {y} is {result}")
